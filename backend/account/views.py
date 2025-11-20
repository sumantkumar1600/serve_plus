from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.decorators import permission_classes
from .models import DonorType, Restaurant, NGO, FoodDonation
from .serializers import (
    DonorTypeSerializer, RestaurantSerializer, NGOSerializer, FoodDonationSerializer
)


def home(request):
    """Landing page with API documentation"""
    
    # Check if user is authenticated
    if request.user.is_authenticated:
        user_section = f"""
            <div class="user-info">
                <span>👤 Welcome, <strong>{request.user.username}</strong>!</span>
                <a href="/profile/" class="user-btn">My Profile</a>
                <a href="/logout/" class="user-btn logout-btn">Logout</a>
            </div>
        """
    else:
        user_section = """
            <div class="user-info">
                <a href="/login/" class="user-btn">Login</a>
                <a href="/register/" class="user-btn register-btn">Sign Up</a>
            </div>
        """
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ServePlus API - Food Donation Management</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }}
            .container {{
                max-width: 1200px;
                margin: 0 auto;
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                overflow: hidden;
            }}
            .header {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 40px;
                text-align: center;
                position: relative;
            }}
            .user-info {{
                position: absolute;
                top: 20px;
                right: 20px;
                display: flex;
                gap: 10px;
                align-items: center;
            }}
            .user-btn {{
                padding: 8px 20px;
                background: rgba(255,255,255,0.2);
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-weight: 600;
                transition: background 0.3s;
            }}
            .user-btn:hover {{
                background: rgba(255,255,255,0.3);
            }}
            .register-btn {{
                background: white;
                color: #667eea;
            }}
            .register-btn:hover {{
                background: #f8f9fa;
            }}
            .logout-btn {{
                background: #dc3545;
            }}
            .logout-btn:hover {{
                background: #c82333;
            }}
            .header h1 {{
                font-size: 2.5em;
                margin-bottom: 10px;
            }}
            .header p {{
                font-size: 1.2em;
                opacity: 0.9;
            }}
            .content {{
                padding: 40px;
            }}
            .section {{
                margin-bottom: 40px;
            }}
            .section h2 {{
                color: #667eea;
                margin-bottom: 20px;
                font-size: 1.8em;
                border-bottom: 3px solid #667eea;
                padding-bottom: 10px;
            }}
            .quick-links {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin-top: 20px;
            }}
            .link-card {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 25px;
                border-radius: 15px;
                text-decoration: none;
                transition: transform 0.3s, box-shadow 0.3s;
                display: block;
            }}
            .link-card:hover {{
                transform: translateY(-5px);
                box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
            }}
            .link-card h3 {{
                font-size: 1.3em;
                margin-bottom: 10px;
            }}
            .link-card p {{
                opacity: 0.9;
                font-size: 0.95em;
            }}
            .endpoint {{
                background: #f8f9fa;
                border-left: 4px solid #667eea;
                padding: 15px 20px;
                margin: 10px 0;
                border-radius: 5px;
                font-family: 'Courier New', monospace;
            }}
            .endpoint .method {{
                display: inline-block;
                padding: 4px 12px;
                border-radius: 4px;
                font-weight: bold;
                margin-right: 10px;
                font-size: 0.85em;
            }}
            .get {{ background: #28a745; color: white; }}
            .post {{ background: #007bff; color: white; }}
            .put {{ background: #ffc107; color: black; }}
            .delete {{ background: #dc3545; color: white; }}
            .endpoint .url {{
                color: #667eea;
                font-weight: bold;
            }}
            .endpoint .desc {{
                color: #6c757d;
                font-size: 0.9em;
                margin-top: 5px;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }}
            .status {{
                background: #d4edda;
                border: 1px solid #c3e6cb;
                color: #155724;
                padding: 15px;
                border-radius: 10px;
                margin-bottom: 30px;
            }}
            .status strong {{
                font-size: 1.1em;
            }}
            .credentials {{
                background: #fff3cd;
                border: 1px solid #ffeaa7;
                padding: 20px;
                border-radius: 10px;
                margin-top: 20px;
            }}
            .credentials h3 {{
                color: #856404;
                margin-bottom: 10px;
            }}
            .credentials code {{
                background: #fff;
                padding: 3px 8px;
                border-radius: 4px;
                color: #667eea;
                font-weight: bold;
            }}
            .footer {{
                background: #f8f9fa;
                padding: 30px;
                text-align: center;
                color: #6c757d;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                {user_section}
                <h1>🍽️ ServePlus API</h1>
                <p>Food Donation Management System</p>
            </div>
            
            <div class="content">
                <div class="status">
                    <strong>✅ Server Status:</strong> Running | 
                    <strong>🗄️ Database:</strong> Connected | 
                    <strong>📊 Sample Data:</strong> Loaded
                </div>

                <div class="section">
                    <h2>🚀 Quick Access</h2>
                    <div class="quick-links">
                        <a href="/admin/" class="link-card">
                            <h3>🔐 Admin Panel</h3>
                            <p>Manage restaurants, NGOs, and donations</p>
                        </a>
                        <a href="/restaurants/" class="link-card">
                            <h3>🏪 Restaurants</h3>
                            <p>View all registered restaurants</p>
                        </a>
                        <a href="/ngos/" class="link-card">
                            <h3>🤝 NGOs</h3>
                            <p>View all registered NGOs</p>
                        </a>
                        <a href="/donations/" class="link-card">
                            <h3>🍽️ Donations</h3>
                            <p>View all food donations</p>
                        </a>
                    </div>
                    
                    <div class="credentials">
                        <h3>🔑 Admin Credentials</h3>
                        <p>Username: <code>admin</code> | Password: <code>admin123</code></p>
                    </div>
                </div>

                <div class="section">
                    <h2>📋 API Endpoints</h2>
                    
                    <h3 style="color: #495057; margin: 20px 0 15px 0;">Donor Types</h3>
                    <div class="endpoint">
                        <span class="method get">GET</span>
                        <span class="url">/api/donor-types/</span>
                        <div class="desc">List all donor types (Restaurant, NGO, Individual, etc.)</div>
                    </div>

                    <h3 style="color: #495057; margin: 20px 0 15px 0;">Restaurants</h3>
                    <div class="endpoint">
                        <span class="method get">GET</span>
                        <span class="url">/api/restaurants/</span>
                        <div class="desc">List all restaurants</div>
                    </div>
                    <div class="endpoint">
                        <span class="method get">GET</span>
                        <span class="url">/api/restaurants/{id}/</span>
                        <div class="desc">Get specific restaurant details</div>
                    </div>

                    <h3 style="color: #495057; margin: 20px 0 15px 0;">NGOs</h3>
                    <div class="endpoint">
                        <span class="method get">GET</span>
                        <span class="url">/api/ngos/</span>
                        <div class="desc">List all NGOs</div>
                    </div>
                    <div class="endpoint">
                        <span class="method get">GET</span>
                        <span class="url">/api/ngos/{id}/</span>
                        <div class="desc">Get specific NGO details</div>
                    </div>

                    <h3 style="color: #495057; margin: 20px 0 15px 0;">Food Donations</h3>
                    <div class="endpoint">
                        <span class="method get">GET</span>
                        <span class="url">/api/food/</span>
                        <div class="desc">List all food donations</div>
                    </div>
                    <div class="endpoint">
                        <span class="method post">POST</span>
                        <span class="url">/api/food/</span>
                        <div class="desc">Create new food donation (authenticated users)</div>
                    </div>
                    <div class="endpoint">
                        <span class="method get">GET</span>
                        <span class="url">/api/food/{id}/</span>
                        <div class="desc">Get specific donation details</div>
                    </div>
                    <div class="endpoint">
                        <span class="method put">PUT</span>
                        <span class="url">/api/food/{id}/</span>
                        <div class="desc">Update donation (admin only)</div>
                    </div>
                    <div class="endpoint">
                        <span class="method delete">DELETE</span>
                        <span class="url">/api/food/{id}/</span>
                        <div class="desc">Delete donation (admin only)</div>
                    </div>
                </div>

                <div class="section">
                    <h2>📚 Documentation</h2>
                    <p style="color: #6c757d; line-height: 1.8;">
                        Complete documentation is available in the project files:<br><br>
                        📖 <strong>ADMIN_FEATURES_GUIDE.md</strong> - Admin panel guide<br>
                        📖 <strong>API_TESTING_GUIDE.md</strong> - API testing examples<br>
                        📖 <strong>README_BACKEND.md</strong> - Complete backend documentation<br>
                        📖 <strong>QUICK_REFERENCE.md</strong> - Quick reference card
                    </p>
                </div>

                <div class="section">
                    <h2>✨ Features</h2>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin-top: 20px;">
                        <div style="padding: 20px; background: #f8f9fa; border-radius: 10px;">
                            <h3 style="color: #667eea; margin-bottom: 10px;">🔐 Admin-Only Models</h3>
                            <p style="color: #6c757d;">Restaurants, NGOs, and Donor Types can only be managed by administrators</p>
                        </div>
                        <div style="padding: 20px; background: #f8f9fa; border-radius: 10px;">
                            <h3 style="color: #667eea; margin-bottom: 10px;">📍 Location Tracking</h3>
                            <p style="color: #6c757d;">GPS coordinates with Google Maps integration for all locations</p>
                        </div>
                        <div style="padding: 20px; background: #f8f9fa; border-radius: 10px;">
                            <h3 style="color: #667eea; margin-bottom: 10px;">🔗 Smart Linking</h3>
                            <p style="color: #6c757d;">Link donations to restaurants, NGOs, or individual donors</p>
                        </div>
                        <div style="padding: 20px; background: #f8f9fa; border-radius: 10px;">
                            <h3 style="color: #667eea; margin-bottom: 10px;">🛡️ Secure API</h3>
                            <p style="color: #6c757d;">Permission-based access control with authentication</p>
                        </div>
                    </div>
                </div>
            </div>

            <div class="footer">
                <p><strong>ServePlus</strong> - Making food donation management simple and efficient</p>
                <p style="margin-top: 10px; font-size: 0.9em;">Built with Django REST Framework</p>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)


# ============================================================================
# DONOR TYPE VIEWS (Read-only for normal users, Admin-only for modifications)
# ============================================================================

class DonorTypeList(APIView):
    """
    List all donor types (read-only for all authenticated users).
    Only admins can create new donor types via admin panel.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Get all active donor types"""
        donor_types = DonorType.objects.filter(is_active=True)
        serializer = DonorTypeSerializer(donor_types, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ============================================================================
# RESTAURANT VIEWS (Read-only for normal users, Admin-only for modifications)
# ============================================================================

class RestaurantList(APIView):
    """
    List all restaurants (read-only for all authenticated users).
    Only admins can create/edit/delete restaurants via admin panel.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Get all active restaurants"""
        restaurants = Restaurant.objects.filter(is_active=True)
        serializer = RestaurantSerializer(restaurants, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class RestaurantDetail(APIView):
    """
    Get details of a specific restaurant (read-only for all authenticated users).
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        """Get restaurant details by ID"""
        try:
            restaurant = Restaurant.objects.get(pk=pk, is_active=True)
            serializer = RestaurantSerializer(restaurant)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Restaurant.DoesNotExist:
            return Response(
                {'error': 'Restaurant not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )


# ============================================================================
# NGO VIEWS (Read-only for normal users, Admin-only for modifications)
# ============================================================================

class NGOList(APIView):
    """
    List all NGOs (read-only for all authenticated users).
    Only admins can create/edit/delete NGOs via admin panel.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Get all active NGOs"""
        ngos = NGO.objects.filter(is_active=True)
        serializer = NGOSerializer(ngos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class NGODetail(APIView):
    """
    Get details of a specific NGO (read-only for all authenticated users).
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        """Get NGO details by ID"""
        try:
            ngo = NGO.objects.get(pk=pk, is_active=True)
            serializer = NGOSerializer(ngo)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except NGO.DoesNotExist:
            return Response(
                {'error': 'NGO not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )


# ============================================================================
# FOOD DONATION VIEWS
# ============================================================================

class FoodDonationList(APIView):
    """
    List all food donations or create a new one.
    All authenticated users can view and create donations.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Get all active food donations"""
        donations = FoodDonation.objects.filter(is_active=True)
        
        # Optional filtering by restaurant or NGO
        restaurant_id = request.query_params.get('restaurant', None)
        ngo_id = request.query_params.get('ngo', None)
        donor_type_id = request.query_params.get('donor_type', None)
        
        if restaurant_id:
            donations = donations.filter(restaurant_id=restaurant_id)
        if ngo_id:
            donations = donations.filter(ngo_id=ngo_id)
        if donor_type_id:
            donations = donations.filter(donor_type_id=donor_type_id)
        
        serializer = FoodDonationSerializer(donations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        """Create a new food donation"""
        serializer = FoodDonationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FoodDonationDetail(APIView):
    """
    Retrieve, update, or delete a food donation.
    All authenticated users can view, only admins can update/delete.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        """Get donation details by ID"""
        try:
            donation = FoodDonation.objects.get(pk=pk, is_active=True)
            serializer = FoodDonationSerializer(donation)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except FoodDonation.DoesNotExist:
            return Response(
                {'error': 'Food donation not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
    
    def put(self, request, pk):
        """Update a donation (admin only)"""
        if not request.user.is_staff:
            return Response(
                {'error': 'Only administrators can update donations'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        try:
            donation = FoodDonation.objects.get(pk=pk)
            serializer = FoodDonationSerializer(donation, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except FoodDonation.DoesNotExist:
            return Response(
                {'error': 'Food donation not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
    
    def delete(self, request, pk):
        """Delete a donation (admin only)"""
        if not request.user.is_staff:
            return Response(
                {'error': 'Only administrators can delete donations'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        try:
            donation = FoodDonation.objects.get(pk=pk)
            donation.delete()
            return Response(
                {'message': 'Food donation deleted successfully'}, 
                status=status.HTTP_204_NO_CONTENT
            )
        except FoodDonation.DoesNotExist:
            return Response(
                {'error': 'Food donation not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
