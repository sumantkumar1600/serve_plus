from django.db import models
from django.contrib.auth.models import User
from django.db.models import Sum, Count
from decimal import Decimal


class DonorType(models.Model):
    """
    Model to store different types of donors (Restaurant, NGO, Individual, Organization, etc.)
    Only admins can add/edit/delete these types.
    """
    donor_type = models.CharField(max_length=100, unique=True, help_text="e.g., Restaurant, NGO, Individual, Organization")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['donor_type']
        verbose_name = "Donor Type"
        verbose_name_plural = "Donor Types"

    def __str__(self):
        return self.donor_type


class Restaurant(models.Model):
    """
    Model to store restaurant information.
    Only admins can add/edit/delete restaurants.
    """
    name = models.CharField(max_length=200)
    address = models.TextField()
    contact_number = models.CharField(max_length=15)
    registration_id = models.CharField(max_length=100, blank=True, null=True, help_text="Optional registration ID")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, help_text="Latitude for location")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, help_text="Longitude for location")
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='restaurants_added', 
                                  limit_choices_to={'is_staff': True}, help_text="Admin user who added this restaurant")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Restaurant"
        verbose_name_plural = "Restaurants"
        indexes = [
            models.Index(fields=['latitude', 'longitude']),
            models.Index(fields=['is_active']),
        ]

    def __str__(self):
        return self.name

    @property
    def location(self):
        """Return location as a tuple (latitude, longitude)"""
        return (float(self.latitude), float(self.longitude))


class NGO(models.Model):
    """
    Model to store NGO information.
    Only admins can add/edit/delete NGOs.
    """
    name = models.CharField(max_length=200)
    description = models.TextField(help_text="Description of the NGO and its mission")
    address = models.TextField()
    contact_number = models.CharField(max_length=15)
    license_registration_number = models.CharField(max_length=100, help_text="License or registration number")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, help_text="Latitude for location")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, help_text="Longitude for location")
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='ngos_added',
                                 limit_choices_to={'is_staff': True}, help_text="Admin user who added this NGO")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "NGO"
        verbose_name_plural = "NGOs"
        indexes = [
            models.Index(fields=['latitude', 'longitude']),
            models.Index(fields=['is_active']),
        ]

    def __str__(self):
        return self.name

    @property
    def location(self):
        """Return location as a tuple (latitude, longitude)"""
        return (float(self.latitude), float(self.longitude))


class FoodDonation(models.Model):
    """
    Model to store food donations.
    Can be linked to a Restaurant or NGO, or be from an individual donor.
    """
    donor_name = models.CharField(max_length=100, help_text="Name of the donor (if individual)")
    food_type = models.CharField(max_length=100)
    quantity = models.CharField(max_length=50)
    location = models.CharField(max_length=255)
    pickup_time = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15)
    description = models.TextField(blank=True)
    
    # Link to Restaurant or NGO (optional - for individual donors, these will be None)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name='donations', help_text="Link to restaurant if donation is from a restaurant")
    ngo = models.ForeignKey(NGO, on_delete=models.SET_NULL, null=True, blank=True,
                            related_name='donations', help_text="Link to NGO if donation is from an NGO")
    donor_type = models.ForeignKey(DonorType, on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name='donations', help_text="Type of donor")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Food Donation"
        verbose_name_plural = "Food Donations"
        indexes = [
            models.Index(fields=['restaurant']),
            models.Index(fields=['ngo']),
            models.Index(fields=['is_active', 'created_at']),
        ]

    def __str__(self):
        if self.restaurant:
            return f"{self.restaurant.name} - {self.food_type}"
        elif self.ngo:
            return f"{self.ngo.name} - {self.food_type}"
        else:
            return f"{self.donor_name} - {self.food_type}"

    def clean(self):
        """Ensure that if restaurant or NGO is set, donor_name can be derived from them"""
        from django.core.exceptions import ValidationError
        if self.restaurant and self.ngo:
            raise ValidationError("A donation cannot be linked to both a restaurant and an NGO.")


# ============================================================================
# GAMIFICATION & REWARDS MODELS
# ============================================================================

class Badge(models.Model):
    """
    Badges that users can earn through donations and activities.
    """
    BADGE_TYPES = [
        ('bronze', 'Bronze'),
        ('silver', 'Silver'),
        ('gold', 'Gold'),
        ('platinum', 'Platinum'),
        ('special', 'Special'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    badge_type = models.CharField(max_length=20, choices=BADGE_TYPES, default='bronze')
    icon = models.CharField(max_length=50, help_text="Emoji or icon identifier", default="🏆")
    requirement = models.IntegerField(help_text="Number of donations/meals required")
    points = models.IntegerField(default=10, help_text="Points awarded for earning this badge")
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['requirement']
        verbose_name = "Badge"
        verbose_name_plural = "Badges"
    
    def __str__(self):
        return f"{self.icon} {self.name}"


class UserProfile(models.Model):
    """
    Extended user profile for gamification and analytics.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    total_points = models.IntegerField(default=0)
    total_donations = models.IntegerField(default=0)
    total_meals_saved = models.IntegerField(default=0)
    total_co2_saved = models.DecimalField(max_digits=10, decimal_places=2, default=0, 
                                          help_text="CO₂ saved in kg")
    badges = models.ManyToManyField(Badge, blank=True, related_name='users')
    level = models.IntegerField(default=1)
    streak_days = models.IntegerField(default=0, help_text="Consecutive days with donations")
    last_donation_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-total_points']
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
    
    def __str__(self):
        return f"{self.user.username} - Level {self.level} ({self.total_points} pts)"
    
    def add_points(self, points):
        """Add points and check for level up"""
        self.total_points += points
        new_level = (self.total_points // 100) + 1
        if new_level > self.level:
            self.level = new_level
        self.save()
    
    def check_and_award_badges(self):
        """Check if user qualifies for new badges"""
        available_badges = Badge.objects.filter(
            is_active=True,
            requirement__lte=self.total_donations
        ).exclude(id__in=self.badges.all())
        
        for badge in available_badges:
            self.badges.add(badge)
            self.add_points(badge.points)


class Achievement(models.Model):
    """
    Track user achievements and milestones.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='achievements')
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    points_earned = models.IntegerField(default=0)
    achieved_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-achieved_at']
        verbose_name = "Achievement"
        verbose_name_plural = "Achievements"
    
    def __str__(self):
        return f"{self.user.username} - {self.title}"


# ============================================================================
# ANALYTICS & TRACKING MODELS
# ============================================================================

class DonationAnalytics(models.Model):
    """
    Daily aggregated analytics for donations.
    """
    date = models.DateField(unique=True)
    total_donations = models.IntegerField(default=0)
    total_meals = models.IntegerField(default=0)
    total_weight_kg = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    co2_saved_kg = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    unique_donors = models.IntegerField(default=0)
    restaurant_donations = models.IntegerField(default=0)
    ngo_donations = models.IntegerField(default=0)
    individual_donations = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date']
        verbose_name = "Donation Analytics"
        verbose_name_plural = "Donation Analytics"
        indexes = [
            models.Index(fields=['-date']),
        ]
    
    def __str__(self):
        return f"Analytics for {self.date}"


class GeographicActivity(models.Model):
    """
    Track geographic distribution of donations for heatmap.
    """
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    location_name = models.CharField(max_length=255)
    donation_count = models.IntegerField(default=0)
    total_meals = models.IntegerField(default=0)
    last_activity = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Geographic Activity"
        verbose_name_plural = "Geographic Activities"
        unique_together = ['latitude', 'longitude']
        indexes = [
            models.Index(fields=['latitude', 'longitude']),
        ]
    
    def __str__(self):
        return f"{self.location_name} - {self.donation_count} donations"


class CarbonSavings(models.Model):
    """
    Track carbon emission savings from food donations.
    Formula: Average 2.5 kg CO₂ per kg of food waste prevented.
    """
    donation = models.OneToOneField(FoodDonation, on_delete=models.CASCADE, related_name='carbon_savings')
    estimated_weight_kg = models.DecimalField(max_digits=8, decimal_places=2, 
                                              help_text="Estimated weight of food in kg")
    co2_saved_kg = models.DecimalField(max_digits=8, decimal_places=2, default=0,
                                       help_text="CO₂ emissions saved in kg")
    calculation_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Carbon Savings"
        verbose_name_plural = "Carbon Savings"
    
    def __str__(self):
        return f"{self.co2_saved_kg} kg CO₂ saved"
    
    def calculate_co2_savings(self):
        """Calculate CO₂ savings based on food weight"""
        # Average 2.5 kg CO₂ per kg of food waste prevented
        CO2_PER_KG = Decimal('2.5')
        self.co2_saved_kg = self.estimated_weight_kg * CO2_PER_KG
        self.save()


class DonorDemographics(models.Model):
    """
    Track donor demographics for analytics.
    """
    DONOR_CATEGORIES = [
        ('restaurant', 'Restaurant'),
        ('ngo', 'NGO'),
        ('individual', 'Individual'),
        ('corporate', 'Corporate'),
        ('community', 'Community Group'),
    ]
    
    donor_category = models.CharField(max_length=20, choices=DONOR_CATEGORIES)
    age_group = models.CharField(max_length=20, blank=True, help_text="e.g., 18-25, 26-35")
    location = models.CharField(max_length=255)
    total_donations = models.IntegerField(default=0)
    total_meals = models.IntegerField(default=0)
    first_donation = models.DateField()
    last_donation = models.DateField()
    
    class Meta:
        verbose_name = "Donor Demographics"
        verbose_name_plural = "Donor Demographics"
    
    def __str__(self):
        return f"{self.donor_category} - {self.location}"


class Report(models.Model):
    """
    Generated reports for export (CSV/PDF).
    """
    REPORT_TYPES = [
        ('daily', 'Daily Report'),
        ('weekly', 'Weekly Report'),
        ('monthly', 'Monthly Report'),
        ('custom', 'Custom Report'),
    ]
    
    EXPORT_FORMATS = [
        ('csv', 'CSV'),
        ('pdf', 'PDF'),
        ('json', 'JSON'),
    ]
    
    title = models.CharField(max_length=200)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES)
    export_format = models.CharField(max_length=10, choices=EXPORT_FORMATS)
    start_date = models.DateField()
    end_date = models.DateField()
    generated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    file_path = models.CharField(max_length=500, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)
    
    # Report data (JSON)
    total_donations = models.IntegerField(default=0)
    total_meals = models.IntegerField(default=0)
    total_co2_saved = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    unique_donors = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-generated_at']
        verbose_name = "Report"
        verbose_name_plural = "Reports"
    
    def __str__(self):
        return f"{self.title} - {self.generated_at.strftime('%Y-%m-%d')}"
