from rest_framework import serializers
from .models import (
    DonorType, Restaurant, NGO, FoodDonation,
    Badge, UserProfile, Achievement,
    DonationAnalytics, GeographicActivity, CarbonSavings,
    DonorDemographics, Report
)


class DonorTypeSerializer(serializers.ModelSerializer):
    """Serializer for DonorType model (read-only for normal users)"""
    class Meta:
        model = DonorType
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class RestaurantSerializer(serializers.ModelSerializer):
    """Serializer for Restaurant model (read-only for normal users)"""
    added_by_username = serializers.CharField(source='added_by.username', read_only=True)
    location = serializers.SerializerMethodField()
    
    class Meta:
        model = Restaurant
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'added_by')
    
    def get_location(self, obj):
        """Return location as a dictionary"""
        if obj.latitude and obj.longitude:
            return {
                'latitude': float(obj.latitude),
                'longitude': float(obj.longitude)
            }
        return None


class NGOSerializer(serializers.ModelSerializer):
    """Serializer for NGO model (read-only for normal users)"""
    added_by_username = serializers.CharField(source='added_by.username', read_only=True)
    location = serializers.SerializerMethodField()
    
    class Meta:
        model = NGO
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'added_by')
    
    def get_location(self, obj):
        """Return location as a dictionary"""
        if obj.latitude and obj.longitude:
            return {
                'latitude': float(obj.latitude),
                'longitude': float(obj.longitude)
            }
        return None


class FoodDonationSerializer(serializers.ModelSerializer):
    """Serializer for FoodDonation model"""
    restaurant_name = serializers.CharField(source='restaurant.name', read_only=True)
    ngo_name = serializers.CharField(source='ngo.name', read_only=True)
    donor_type_name = serializers.CharField(source='donor_type.donor_type', read_only=True)
    
    class Meta:
        model = FoodDonation
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')
    
    def validate(self, data):
        """Validate that restaurant and NGO are not both set"""
        restaurant = data.get('restaurant')
        ngo = data.get('ngo')
        
        if restaurant and ngo:
            raise serializers.ValidationError(
                "A donation cannot be linked to both a restaurant and an NGO."
            )
        
        # If restaurant or NGO is set, donor_name is optional
        if not restaurant and not ngo:
            if not data.get('donor_name'):
                raise serializers.ValidationError(
                    "Donor name is required when donation is not linked to a restaurant or NGO."
                )
        
        return data



# ============================================================================
# GAMIFICATION SERIALIZERS
# ============================================================================

class BadgeSerializer(serializers.ModelSerializer):
    """Serializer for Badge model"""
    class Meta:
        model = Badge
        fields = '__all__'


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for UserProfile model"""
    username = serializers.CharField(source='user.username', read_only=True)
    badges = BadgeSerializer(many=True, read_only=True)
    
    class Meta:
        model = UserProfile
        fields = '__all__'


class AchievementSerializer(serializers.ModelSerializer):
    """Serializer for Achievement model"""
    username = serializers.CharField(source='user.username', read_only=True)
    badge_name = serializers.CharField(source='badge.name', read_only=True)
    
    class Meta:
        model = Achievement
        fields = '__all__'


class LeaderboardSerializer(serializers.Serializer):
    """Serializer for leaderboard data"""
    rank = serializers.IntegerField()
    username = serializers.CharField()
    total_points = serializers.IntegerField()
    total_donations = serializers.IntegerField()
    total_meals_saved = serializers.IntegerField()
    level = serializers.IntegerField()
    badges_count = serializers.IntegerField()


# ============================================================================
# ANALYTICS SERIALIZERS
# ============================================================================

class DonationAnalyticsSerializer(serializers.ModelSerializer):
    """Serializer for DonationAnalytics model"""
    class Meta:
        model = DonationAnalytics
        fields = '__all__'


class GeographicActivitySerializer(serializers.ModelSerializer):
    """Serializer for GeographicActivity model"""
    class Meta:
        model = GeographicActivity
        fields = '__all__'


class CarbonSavingsSerializer(serializers.ModelSerializer):
    """Serializer for CarbonSavings model"""
    donation_details = FoodDonationSerializer(source='donation', read_only=True)
    
    class Meta:
        model = CarbonSavings
        fields = '__all__'


class DonorDemographicsSerializer(serializers.ModelSerializer):
    """Serializer for DonorDemographics model"""
    class Meta:
        model = DonorDemographics
        fields = '__all__'


class ReportSerializer(serializers.ModelSerializer):
    """Serializer for Report model"""
    generated_by_username = serializers.CharField(source='generated_by.username', read_only=True)
    
    class Meta:
        model = Report
        fields = '__all__'


class AnalyticsDashboardSerializer(serializers.Serializer):
    """Serializer for comprehensive analytics dashboard"""
    total_donations = serializers.IntegerField()
    total_meals_saved = serializers.IntegerField()
    total_co2_saved = serializers.DecimalField(max_digits=10, decimal_places=2)
    active_donors = serializers.IntegerField()
    active_restaurants = serializers.IntegerField()
    active_ngos = serializers.IntegerField()
    donations_this_month = serializers.IntegerField()
    donations_this_week = serializers.IntegerField()
    top_donors = serializers.ListField()
    recent_activities = serializers.ListField()
    geographic_distribution = serializers.ListField()
