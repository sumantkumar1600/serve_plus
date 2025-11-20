"""
Alternative URL configuration using DRF ViewSets and Routers.
This provides a more RESTful API structure.

To use this configuration:
1. In serveplus/urls.py, replace the current URL patterns with:
   
   from django.contrib import admin
   from django.urls import path, include
   from account.views import home
   
   urlpatterns = [
       path('admin/', admin.site.urls),
       path('', home),
       path('api/', include('account.urls_viewsets')),
   ]

This will provide the following endpoints:

Donor Types:
- GET    /api/donor-types/              - List all donor types
- GET    /api/donor-types/{id}/         - Get donor type details
- GET    /api/donor-types/statistics/   - Get donation statistics by type

Restaurants:
- GET    /api/restaurants/              - List all restaurants
- GET    /api/restaurants/{id}/         - Get restaurant details
- GET    /api/restaurants/{id}/donations/ - Get donations from restaurant
- GET    /api/restaurants/nearby/?lat=X&lng=Y&radius=Z - Find nearby restaurants

NGOs:
- GET    /api/ngos/                     - List all NGOs
- GET    /api/ngos/{id}/                - Get NGO details
- GET    /api/ngos/{id}/donations/      - Get donations from NGO
- GET    /api/ngos/nearby/?lat=X&lng=Y&radius=Z - Find nearby NGOs

Food Donations:
- GET    /api/donations/                - List all donations
- POST   /api/donations/                - Create new donation
- GET    /api/donations/{id}/           - Get donation details
- PUT    /api/donations/{id}/           - Update donation (admin only)
- PATCH  /api/donations/{id}/           - Partial update (admin only)
- DELETE /api/donations/{id}/           - Delete donation (admin only)
- GET    /api/donations/by_restaurant/?restaurant_id=X - Filter by restaurant
- GET    /api/donations/by_ngo/?ngo_id=X - Filter by NGO
- GET    /api/donations/statistics/     - Get donation statistics
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .viewsets import (
    DonorTypeViewSet,
    RestaurantViewSet,
    NGOViewSet,
    FoodDonationViewSet
)

# Create router and register viewsets
router = DefaultRouter()
router.register(r'donor-types', DonorTypeViewSet, basename='donortype')
router.register(r'restaurants', RestaurantViewSet, basename='restaurant')
router.register(r'ngos', NGOViewSet, basename='ngo')
router.register(r'donations', FoodDonationViewSet, basename='fooddonation')

# URL patterns
urlpatterns = [
    path('', include(router.urls)),
]
