"""
ViewSet-based API views for ServePlus application.
This is an alternative to the class-based views in views.py.
Uses Django REST Framework ViewSets for cleaner, more maintainable code.

To use these ViewSets, update urls.py to use DRF routers.
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.db.models import Count, Q
from .models import DonorType, Restaurant, NGO, FoodDonation
from .serializers import (
    DonorTypeSerializer, RestaurantSerializer, NGOSerializer, FoodDonationSerializer
)
from .permissions import IsAdminOrReadOnly


class DonorTypeViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for DonorType model.
    Read-only for all authenticated users.
    Admin can add/edit/delete via admin panel only.
    """
    queryset = DonorType.objects.filter(is_active=True)
    serializer_class = DonorTypeSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get statistics about donations by donor type"""
        stats = DonorType.objects.annotate(
            donation_count=Count('donations', filter=Q(donations__is_active=True))
        ).values('id', 'donor_type', 'donation_count')
        
        return Response(stats)


class RestaurantViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for Restaurant model.
    Read-only for all authenticated users.
    Admin can add/edit/delete via admin panel only.
    """
    queryset = Restaurant.objects.filter(is_active=True)
    serializer_class = RestaurantSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ['name', 'address', 'contact_number']
    filterset_fields = ['is_active']
    ordering_fields = ['name', 'created_at']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['get'])
    def donations(self, request, pk=None):
        """Get all donations from this restaurant"""
        restaurant = self.get_object()
        donations = restaurant.donations.filter(is_active=True)
        serializer = FoodDonationSerializer(donations, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def nearby(self, request):
        """
        Find restaurants near a location.
        Query params: lat, lng, radius (in degrees, default 0.1)
        """
        try:
            lat = float(request.query_params.get('lat'))
            lng = float(request.query_params.get('lng'))
            radius = float(request.query_params.get('radius', 0.1))
            
            restaurants = Restaurant.objects.filter(
                latitude__range=(lat - radius, lat + radius),
                longitude__range=(lng - radius, lng + radius),
                is_active=True
            )
            
            serializer = self.get_serializer(restaurants, many=True)
            return Response(serializer.data)
        except (TypeError, ValueError):
            return Response(
                {'error': 'Invalid latitude or longitude'},
                status=status.HTTP_400_BAD_REQUEST
            )


class NGOViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for NGO model.
    Read-only for all authenticated users.
    Admin can add/edit/delete via admin panel only.
    """
    queryset = NGO.objects.filter(is_active=True)
    serializer_class = NGOSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ['name', 'description', 'address', 'contact_number']
    filterset_fields = ['is_active']
    ordering_fields = ['name', 'created_at']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['get'])
    def donations(self, request, pk=None):
        """Get all donations from this NGO"""
        ngo = self.get_object()
        donations = ngo.donations.filter(is_active=True)
        serializer = FoodDonationSerializer(donations, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def nearby(self, request):
        """
        Find NGOs near a location.
        Query params: lat, lng, radius (in degrees, default 0.1)
        """
        try:
            lat = float(request.query_params.get('lat'))
            lng = float(request.query_params.get('lng'))
            radius = float(request.query_params.get('radius', 0.1))
            
            ngos = NGO.objects.filter(
                latitude__range=(lat - radius, lat + radius),
                longitude__range=(lng - radius, lng + radius),
                is_active=True
            )
            
            serializer = self.get_serializer(ngos, many=True)
            return Response(serializer.data)
        except (TypeError, ValueError):
            return Response(
                {'error': 'Invalid latitude or longitude'},
                status=status.HTTP_400_BAD_REQUEST
            )


class FoodDonationViewSet(viewsets.ModelViewSet):
    """
    ViewSet for FoodDonation model.
    All authenticated users can view and create.
    Only admins can update and delete.
    """
    queryset = FoodDonation.objects.filter(is_active=True)
    serializer_class = FoodDonationSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ['donor_name', 'food_type', 'location']
    filterset_fields = ['restaurant', 'ngo', 'donor_type', 'is_active']
    ordering_fields = ['created_at', 'pickup_time']
    ordering = ['-created_at']
    
    def get_permissions(self):
        """
        Custom permissions:
        - List, Retrieve, Create: All authenticated users
        - Update, Partial Update, Destroy: Admin only
        """
        if self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    @action(detail=False, methods=['get'])
    def by_restaurant(self, request):
        """Get donations filtered by restaurant"""
        restaurant_id = request.query_params.get('restaurant_id')
        if not restaurant_id:
            return Response(
                {'error': 'restaurant_id parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        donations = self.queryset.filter(restaurant_id=restaurant_id)
        serializer = self.get_serializer(donations, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_ngo(self, request):
        """Get donations filtered by NGO"""
        ngo_id = request.query_params.get('ngo_id')
        if not ngo_id:
            return Response(
                {'error': 'ngo_id parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        donations = self.queryset.filter(ngo_id=ngo_id)
        serializer = self.get_serializer(donations, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get donation statistics"""
        total_donations = self.queryset.count()
        by_type = self.queryset.values('donor_type__donor_type').annotate(
            count=Count('id')
        )
        by_restaurant = self.queryset.filter(restaurant__isnull=False).count()
        by_ngo = self.queryset.filter(ngo__isnull=False).count()
        by_individual = self.queryset.filter(
            restaurant__isnull=True, ngo__isnull=True
        ).count()
        
        return Response({
            'total_donations': total_donations,
            'by_donor_type': list(by_type),
            'from_restaurants': by_restaurant,
            'from_ngos': by_ngo,
            'from_individuals': by_individual
        })
