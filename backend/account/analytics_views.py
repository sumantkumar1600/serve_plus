"""
Views for advanced analytics: dashboards, reports, carbon savings.
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.db.models import Count, Sum, Avg, Q
from django.db.models.functions import TruncDate, TruncWeek, TruncMonth
from datetime import datetime, timedelta
from decimal import Decimal
import csv
import json
from django.http import HttpResponse
from .models import (
    FoodDonation, Restaurant, NGO, DonorType,
    DonationAnalytics, GeographicActivity, CarbonSavings,
    DonorDemographics, Report, UserProfile
)
from .serializers import (
    DonationAnalyticsSerializer, GeographicActivitySerializer,
    CarbonSavingsSerializer, DonorDemographicsSerializer,
    ReportSerializer, AnalyticsDashboardSerializer
)


class AnalyticsDashboardView(APIView):
    """Comprehensive analytics dashboard"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        # Overall statistics
        total_donations = FoodDonation.objects.filter(is_active=True).count()
        total_meals = FoodDonation.objects.filter(is_active=True).count() * 50  # Estimate
        
        # Carbon savings
        total_co2 = CarbonSavings.objects.aggregate(
            total=Sum('co2_saved_kg')
        )['total'] or 0
        
        # Active entities
        active_donors = UserProfile.objects.filter(total_donations__gt=0).count()
        active_restaurants = Restaurant.objects.filter(is_active=True).count()
        active_ngos = NGO.objects.filter(is_active=True).count()
        
        # Time-based stats
        now = datetime.now()
        donations_this_month = FoodDonation.objects.filter(
            created_at__gte=now - timedelta(days=30),
            is_active=True
        ).count()
        donations_this_week = FoodDonation.objects.filter(
            created_at__gte=now - timedelta(days=7),
            is_active=True
        ).count()
        
        # Top donors
        top_donors = UserProfile.objects.order_by('-total_points')[:5].values(
            'user__username', 'total_points', 'total_donations', 'total_meals_saved'
        )
        
        # Recent activities
        recent_donations = FoodDonation.objects.filter(
            is_active=True
        ).order_by('-created_at')[:10].values(
            'food_type', 'quantity', 'created_at', 'donor_name'
        )
        
        # Geographic distribution
        geo_data = GeographicActivity.objects.all()[:20].values(
            'location_name', 'donation_count', 'total_meals', 'latitude', 'longitude'
        )
        
        dashboard_data = {
            'total_donations': total_donations,
            'total_meals_saved': total_meals,
            'total_co2_saved': float(total_co2),
            'active_donors': active_donors,
            'active_restaurants': active_restaurants,
            'active_ngos': active_ngos,
            'donations_this_month': donations_this_month,
            'donations_this_week': donations_this_week,
            'top_donors': list(top_donors),
            'recent_activities': list(recent_donations),
            'geographic_distribution': list(geo_data)
        }
        
        return Response(dashboard_data)


class TimeSeriesAnalyticsView(APIView):
    """Time-series data for graphs"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        period = request.query_params.get('period', 'month')  # day, week, month, year
        
        if period == 'day':
            # Last 30 days
            start_date = datetime.now() - timedelta(days=30)
            donations = FoodDonation.objects.filter(
                created_at__gte=start_date
            ).annotate(
                date=TruncDate('created_at')
            ).values('date').annotate(
                count=Count('id')
            ).order_by('date')
        elif period == 'week':
            # Last 12 weeks
            start_date = datetime.now() - timedelta(weeks=12)
            donations = FoodDonation.objects.filter(
                created_at__gte=start_date
            ).annotate(
                week=TruncWeek('created_at')
            ).values('week').annotate(
                count=Count('id')
            ).order_by('week')
        elif period == 'month':
            # Last 12 months
            start_date = datetime.now() - timedelta(days=365)
            donations = FoodDonation.objects.filter(
                created_at__gte=start_date
            ).annotate(
                month=TruncMonth('created_at')
            ).values('month').annotate(
                count=Count('id')
            ).order_by('month')
        else:
            donations = []
        
        return Response(list(donations))


class GeographicHeatmapView(APIView):
    """Geographic heatmap data"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        # Get all geographic activities
        activities = GeographicActivity.objects.all()
        serializer = GeographicActivitySerializer(activities, many=True)
        
        # Also include restaurants and NGOs
        restaurants = Restaurant.objects.filter(is_active=True).values(
            'name', 'latitude', 'longitude', 'address'
        ).annotate(
            donation_count=Count('donations')
        )
        
        ngos = NGO.objects.filter(is_active=True).values(
            'name', 'latitude', 'longitude', 'address'
        ).annotate(
            donation_count=Count('donations')
        )
        
        return Response({
            'activities': serializer.data,
            'restaurants': list(restaurants),
            'ngos': list(ngos)
        })


class CarbonSavingsView(APIView):
    """Carbon emission savings data"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        # Total carbon savings
        total_savings = CarbonSavings.objects.aggregate(
            total_co2=Sum('co2_saved_kg'),
            total_weight=Sum('estimated_weight_kg')
        )
        
        # Carbon savings over time
        savings_timeline = CarbonSavings.objects.annotate(
            date=TruncDate('calculation_date')
        ).values('date').annotate(
            daily_co2=Sum('co2_saved_kg')
        ).order_by('date')
        
        # Equivalent metrics
        total_co2 = total_savings['total_co2'] or 0
        
        # Fun equivalents
        trees_planted = float(total_co2) / 21  # 1 tree absorbs ~21kg CO2/year
        cars_off_road = float(total_co2) / 4600  # Average car emits 4.6 tons/year
        
        return Response({
            'total_co2_saved_kg': total_savings['total_co2'],
            'total_weight_kg': total_savings['total_weight'],
            'trees_equivalent': round(trees_planted, 2),
            'cars_off_road_days': round(cars_off_road * 365, 2),
            'timeline': list(savings_timeline)
        })
    
    def post(self, request):
        """Calculate carbon savings for a donation"""
        donation_id = request.data.get('donation_id')
        estimated_weight = request.data.get('estimated_weight_kg')
        
        try:
            donation = FoodDonation.objects.get(id=donation_id)
            
            # Create or update carbon savings
            carbon_savings, created = CarbonSavings.objects.get_or_create(
                donation=donation,
                defaults={'estimated_weight_kg': estimated_weight}
            )
            
            if not created:
                carbon_savings.estimated_weight_kg = estimated_weight
            
            carbon_savings.calculate_co2_savings()
            
            serializer = CarbonSavingsSerializer(carbon_savings)
            return Response(serializer.data)
        except FoodDonation.DoesNotExist:
            return Response(
                {'error': 'Donation not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class DonorDemographicsView(APIView):
    """Donor demographics and statistics"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        demographics = DonorDemographics.objects.all()
        serializer = DonorDemographicsSerializer(demographics, many=True)
        
        # Category breakdown
        category_stats = DonorDemographics.objects.values('donor_category').annotate(
            total_donors=Count('id'),
            total_donations=Sum('total_donations'),
            total_meals=Sum('total_meals')
        )
        
        return Response({
            'demographics': serializer.data,
            'category_breakdown': list(category_stats)
        })


class ExportReportView(APIView):
    """Generate and export reports"""
    permission_classes = [IsAdminUser]
    
    def post(self, request):
        report_type = request.data.get('report_type', 'monthly')
        export_format = request.data.get('export_format', 'csv')
        start_date = request.data.get('start_date')
        end_date = request.data.get('end_date')
        
        # Get donations in date range
        donations = FoodDonation.objects.filter(
            created_at__gte=start_date,
            created_at__lte=end_date,
            is_active=True
        )
        
        # Calculate statistics
        total_donations = donations.count()
        total_meals = total_donations * 50  # Estimate
        
        carbon_savings = CarbonSavings.objects.filter(
            donation__in=donations
        ).aggregate(total=Sum('co2_saved_kg'))['total'] or 0
        
        unique_donors = donations.values('donor_name').distinct().count()
        
        # Create report record
        report = Report.objects.create(
            title=f"{report_type.title()} Report",
            report_type=report_type,
            export_format=export_format,
            start_date=start_date,
            end_date=end_date,
            generated_by=request.user,
            total_donations=total_donations,
            total_meals=total_meals,
            total_co2_saved=carbon_savings,
            unique_donors=unique_donors
        )
        
        if export_format == 'csv':
            return self.export_csv(donations, report)
        elif export_format == 'json':
            return self.export_json(donations, report)
        else:
            return Response({'message': 'PDF export coming soon'})
    
    def export_csv(self, donations, report):
        """Export data as CSV"""
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="report_{report.id}.csv"'
        
        writer = csv.writer(response)
        writer.writerow([
            'Date', 'Donor Name', 'Food Type', 'Quantity', 
            'Location', 'Pickup Time', 'Contact'
        ])
        
        for donation in donations:
            writer.writerow([
                donation.created_at.strftime('%Y-%m-%d'),
                donation.donor_name,
                donation.food_type,
                donation.quantity,
                donation.location,
                donation.pickup_time,
                donation.contact_number
            ])
        
        return response
    
    def export_json(self, donations, report):
        """Export data as JSON"""
        data = {
            'report_id': report.id,
            'generated_at': report.generated_at.isoformat(),
            'period': f"{report.start_date} to {report.end_date}",
            'summary': {
                'total_donations': report.total_donations,
                'total_meals': report.total_meals,
                'total_co2_saved': float(report.total_co2_saved),
                'unique_donors': report.unique_donors
            },
            'donations': list(donations.values(
                'donor_name', 'food_type', 'quantity', 'location',
                'pickup_time', 'contact_number', 'created_at'
            ))
        }
        
        response = HttpResponse(
            json.dumps(data, indent=2, default=str),
            content_type='application/json'
        )
        response['Content-Disposition'] = f'attachment; filename="report_{report.id}.json"'
        return response


class ReportListView(APIView):
    """List all generated reports"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        reports = Report.objects.all().order_by('-generated_at')
        serializer = ReportSerializer(reports, many=True)
        return Response(serializer.data)
