from django.contrib import admin
from django.urls import path
from account.views import (
    home,
    DonorTypeList,
    RestaurantList, RestaurantDetail,
    NGOList, NGODetail,
    FoodDonationList, FoodDonationDetail
)
from account.web_views import (
    restaurants_page, ngos_page, donations_page
)
from account.auth_views import (
    login_page, register_page, logout_view, profile_page
)
from account.gamification_views import (
    BadgeList, UserProfileView, LeaderboardView,
    UserAchievements, UserStatsView, AwardBadgeView
)
from account.analytics_views import (
    AnalyticsDashboardView, TimeSeriesAnalyticsView,
    GeographicHeatmapView, CarbonSavingsView,
    DonorDemographicsView, ExportReportView, ReportListView
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    
    # Authentication pages
    path('login/', login_page, name="login"),
    path('register/', register_page, name="register"),
    path('logout/', logout_view, name="logout"),
    path('profile/', profile_page, name="profile"),
    
    # Web pages (HTML views)
    path('restaurants/', restaurants_page, name="restaurants_page"),
    path('ngos/', ngos_page, name="ngos_page"),
    path('donations/', donations_page, name="donations_page"),
    
    # Donor Type endpoints
    path('api/donor-types/', DonorTypeList.as_view(), name="donor_type_list"),
    
    # Restaurant endpoints
    path('api/restaurants/', RestaurantList.as_view(), name="restaurant_list"),
    path('api/restaurants/<int:pk>/', RestaurantDetail.as_view(), name="restaurant_detail"),
    
    # NGO endpoints
    path('api/ngos/', NGOList.as_view(), name="ngo_list"),
    path('api/ngos/<int:pk>/', NGODetail.as_view(), name="ngo_detail"),
    
    # Food Donation endpoints
    path('api/food/', FoodDonationList.as_view(), name="food_list"),
    path('api/food/<int:pk>/', FoodDonationDetail.as_view(), name="food_detail"),
    
    # Gamification endpoints
    path('api/badges/', BadgeList.as_view(), name="badge_list"),
    path('api/profile/', UserProfileView.as_view(), name="user_profile"),
    path('api/leaderboard/', LeaderboardView.as_view(), name="leaderboard"),
    path('api/achievements/', UserAchievements.as_view(), name="user_achievements"),
    path('api/stats/', UserStatsView.as_view(), name="user_stats"),
    path('api/award-badge/', AwardBadgeView.as_view(), name="award_badge"),
    
    # Analytics endpoints
    path('api/analytics/dashboard/', AnalyticsDashboardView.as_view(), name="analytics_dashboard"),
    path('api/analytics/timeseries/', TimeSeriesAnalyticsView.as_view(), name="timeseries"),
    path('api/analytics/heatmap/', GeographicHeatmapView.as_view(), name="heatmap"),
    path('api/analytics/carbon/', CarbonSavingsView.as_view(), name="carbon_savings"),
    path('api/analytics/demographics/', DonorDemographicsView.as_view(), name="demographics"),
    path('api/analytics/export/', ExportReportView.as_view(), name="export_report"),
    path('api/analytics/reports/', ReportListView.as_view(), name="report_list"),
]
