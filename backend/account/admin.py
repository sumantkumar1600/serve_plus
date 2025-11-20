from django.contrib import admin
from django.contrib.auth.models import User
from django.utils.html import format_html
from django.core.exceptions import PermissionDenied
from .models import (
    DonorType, Restaurant, NGO, FoodDonation,
    Badge, UserProfile, Achievement,
    DonationAnalytics, GeographicActivity, CarbonSavings,
    DonorDemographics, Report
)


# ============================================================================
# ADMIN PERMISSIONS AND SECURITY
# ============================================================================

class AdminOnlyMixin:
    """
    Mixin to ensure only staff/admin users can add, edit, or delete models.
    Normal users will have read-only access.
    """
    def has_add_permission(self, request):
        """Only staff/admin can add"""
        return request.user.is_staff

    def has_change_permission(self, request, obj=None):
        """Only staff/admin can edit"""
        return request.user.is_staff

    def has_delete_permission(self, request, obj=None):
        """Only staff/admin can delete"""
        return request.user.is_staff

    def has_view_permission(self, request, obj=None):
        """All authenticated users can view (read-only for non-staff)"""
        return request.user.is_authenticated


# ============================================================================
# DONOR TYPE ADMIN
# ============================================================================

@admin.register(DonorType)
class DonorTypeAdmin(AdminOnlyMixin, admin.ModelAdmin):
    """
    Admin interface for DonorType model.
    Only admins can add/edit/delete donor types.
    """
    list_display = ('donor_type', 'is_active', 'created_at', 'updated_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('donor_type',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Donor Type Information', {
            'fields': ('donor_type', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        """Make timestamps readonly"""
        if obj:  # editing an existing object
            return self.readonly_fields
        return ('created_at', 'updated_at')


# ============================================================================
# RESTAURANT ADMIN
# ============================================================================

@admin.register(Restaurant)
class RestaurantAdmin(AdminOnlyMixin, admin.ModelAdmin):
    """
    Admin interface for Restaurant model.
    Only admins can add/edit/delete restaurants.
    """
    list_display = ('name', 'contact_number', 'address_preview', 'location_link', 
                    'is_active', 'added_by', 'created_at')
    list_filter = ('is_active', 'created_at', 'added_by')
    search_fields = ('name', 'address', 'contact_number', 'registration_id')
    readonly_fields = ('created_at', 'updated_at', 'location_display')
    
    fieldsets = (
        ('Restaurant Information', {
            'fields': ('name', 'address', 'contact_number', 'registration_id')
        }),
        ('Location', {
            'fields': ('latitude', 'longitude', 'location_display')
        }),
        ('Status', {
            'fields': ('is_active', 'added_by')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def address_preview(self, obj):
        """Display truncated address in list view"""
        if len(obj.address) > 50:
            return obj.address[:50] + "..."
        return obj.address
    address_preview.short_description = "Address"

    def location_link(self, obj):
        """Display clickable Google Maps link"""
        if obj.latitude and obj.longitude:
            url = f"https://www.google.com/maps?q={obj.latitude},{obj.longitude}"
            return format_html('<a href="{}" target="_blank">View on Map</a>', url)
        return "N/A"
    location_link.short_description = "Location"

    def location_display(self, obj):
        """Display location coordinates in detail view"""
        if obj.latitude and obj.longitude:
            return f"Lat: {obj.latitude}, Lng: {obj.longitude}"
        return "Not set"
    location_display.short_description = "Coordinates"

    def get_readonly_fields(self, request, obj=None):
        """Make timestamps and location display readonly"""
        if obj:
            return self.readonly_fields
        return ('created_at', 'updated_at', 'location_display')

    def save_model(self, request, obj, form, change):
        """Automatically set added_by to current user if not set"""
        if not change:  # Creating new object
            obj.added_by = request.user
        super().save_model(request, obj, form, change)


# ============================================================================
# NGO ADMIN
# ============================================================================

@admin.register(NGO)
class NGOAdmin(AdminOnlyMixin, admin.ModelAdmin):
    """
    Admin interface for NGO model.
    Only admins can add/edit/delete NGOs.
    """
    list_display = ('name', 'contact_number', 'address_preview', 'license_registration_number',
                    'location_link', 'is_active', 'added_by', 'created_at')
    list_filter = ('is_active', 'created_at', 'added_by')
    search_fields = ('name', 'description', 'address', 'contact_number', 'license_registration_number')
    readonly_fields = ('created_at', 'updated_at', 'location_display')
    
    fieldsets = (
        ('NGO Information', {
            'fields': ('name', 'description', 'address', 'contact_number', 'license_registration_number')
        }),
        ('Location', {
            'fields': ('latitude', 'longitude', 'location_display')
        }),
        ('Status', {
            'fields': ('is_active', 'added_by')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def address_preview(self, obj):
        """Display truncated address in list view"""
        if len(obj.address) > 50:
            return obj.address[:50] + "..."
        return obj.address
    address_preview.short_description = "Address"

    def location_link(self, obj):
        """Display clickable Google Maps link"""
        if obj.latitude and obj.longitude:
            url = f"https://www.google.com/maps?q={obj.latitude},{obj.longitude}"
            return format_html('<a href="{}" target="_blank">View on Map</a>', url)
        return "N/A"
    location_link.short_description = "Location"

    def location_display(self, obj):
        """Display location coordinates in detail view"""
        if obj.latitude and obj.longitude:
            return f"Lat: {obj.latitude}, Lng: {obj.longitude}"
        return "Not set"
    location_display.short_description = "Coordinates"

    def get_readonly_fields(self, request, obj=None):
        """Make timestamps and location display readonly"""
        if obj:
            return self.readonly_fields
        return ('created_at', 'updated_at', 'location_display')

    def save_model(self, request, obj, form, change):
        """Automatically set added_by to current user if not set"""
        if not change:  # Creating new object
            obj.added_by = request.user
        super().save_model(request, obj, form, change)


# ============================================================================
# FOOD DONATION ADMIN
# ============================================================================

@admin.register(FoodDonation)
class FoodDonationAdmin(admin.ModelAdmin):
    """
    Admin interface for FoodDonation model.
    All users can view, but only admins can edit/delete.
    """
    list_display = ('donation_source', 'food_type', 'quantity', 'location', 
                    'pickup_time', 'is_active', 'created_at')
    list_filter = ('food_type', 'is_active', 'donor_type', 'created_at', 'restaurant', 'ngo')
    search_fields = ('donor_name', 'food_type', 'location', 'contact_number', 
                     'restaurant__name', 'ngo__name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Donation Information', {
            'fields': ('food_type', 'quantity', 'description')
        }),
        ('Donor Information', {
            'fields': ('donor_type', 'restaurant', 'ngo', 'donor_name', 'contact_number'),
            'description': 'Link to Restaurant or NGO, or provide individual donor name'
        }),
        ('Pickup Details', {
            'fields': ('location', 'pickup_time')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def donation_source(self, obj):
        """Display the source of donation (Restaurant, NGO, or Individual)"""
        if obj.restaurant:
            return format_html('<strong>Restaurant:</strong> {}', obj.restaurant.name)
        elif obj.ngo:
            return format_html('<strong>NGO:</strong> {}', obj.ngo.name)
        else:
            return format_html('<strong>Individual:</strong> {}', obj.donor_name)
    donation_source.short_description = "Donation Source"

    def has_add_permission(self, request):
        """All authenticated users can add donations"""
        return request.user.is_authenticated

    def has_change_permission(self, request, obj=None):
        """Only staff/admin can edit donations"""
        return request.user.is_staff

    def has_delete_permission(self, request, obj=None):
        """Only staff/admin can delete donations"""
        return request.user.is_staff

    def has_view_permission(self, request, obj=None):
        """All authenticated users can view donations"""
        return request.user.is_authenticated


# ============================================================================
# OPTIONAL: Import/Export Support (uncomment if django-import-export is installed)
# ============================================================================

# To enable import/export functionality, install django-import-export:
# pip install django-import-export
# Then add 'import_export' to INSTALLED_APPS in settings.py
# 
# from import_export import resources
# from import_export.admin import ImportExportModelAdmin
# 
# class RestaurantResource(resources.ModelResource):
#     class Meta:
#         model = Restaurant
#         fields = ('name', 'address', 'contact_number', 'registration_id', 
#                   'latitude', 'longitude', 'is_active')
# 
# class RestaurantAdmin(AdminOnlyMixin, ImportExportModelAdmin):
#     resource_class = RestaurantResource
#     # ... rest of the admin configuration



# ============================================================================
# GAMIFICATION ADMIN
# ============================================================================

@admin.register(Badge)
class BadgeAdmin(admin.ModelAdmin):
    """Admin interface for Badge model"""
    list_display = ('icon', 'name', 'badge_type', 'requirement', 'points', 'is_active')
    list_filter = ('badge_type', 'is_active')
    search_fields = ('name', 'description')
    
    fieldsets = (
        ('Badge Information', {
            'fields': ('name', 'description', 'icon', 'badge_type')
        }),
        ('Requirements', {
            'fields': ('requirement', 'points')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """Admin interface for UserProfile model"""
    list_display = ('user', 'level', 'total_points', 'total_donations', 
                    'total_meals_saved', 'total_co2_saved', 'streak_days')
    list_filter = ('level', 'created_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('badges',)
    
    fieldsets = (
        ('User', {
            'fields': ('user',)
        }),
        ('Statistics', {
            'fields': ('total_points', 'total_donations', 'total_meals_saved', 
                      'total_co2_saved', 'level', 'streak_days')
        }),
        ('Badges', {
            'fields': ('badges',)
        }),
        ('Timestamps', {
            'fields': ('last_donation_date', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    """Admin interface for Achievement model"""
    list_display = ('user', 'title', 'badge', 'points_earned', 'achieved_at')
    list_filter = ('achieved_at', 'badge')
    search_fields = ('user__username', 'title', 'description')
    readonly_fields = ('achieved_at',)


# ============================================================================
# ANALYTICS ADMIN
# ============================================================================

@admin.register(DonationAnalytics)
class DonationAnalyticsAdmin(admin.ModelAdmin):
    """Admin interface for DonationAnalytics model"""
    list_display = ('date', 'total_donations', 'total_meals', 'co2_saved_kg', 
                    'unique_donors', 'restaurant_donations', 'ngo_donations')
    list_filter = ('date',)
    search_fields = ('date',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Date', {
            'fields': ('date',)
        }),
        ('Donation Statistics', {
            'fields': ('total_donations', 'total_meals', 'total_weight_kg', 
                      'unique_donors')
        }),
        ('By Type', {
            'fields': ('restaurant_donations', 'ngo_donations', 'individual_donations')
        }),
        ('Environmental Impact', {
            'fields': ('co2_saved_kg',)
        }),
    )


@admin.register(GeographicActivity)
class GeographicActivityAdmin(admin.ModelAdmin):
    """Admin interface for GeographicActivity model"""
    list_display = ('location_name', 'donation_count', 'total_meals', 
                    'latitude', 'longitude', 'last_activity')
    search_fields = ('location_name',)
    readonly_fields = ('last_activity',)


@admin.register(CarbonSavings)
class CarbonSavingsAdmin(admin.ModelAdmin):
    """Admin interface for CarbonSavings model"""
    list_display = ('donation', 'estimated_weight_kg', 'co2_saved_kg', 'calculation_date')
    list_filter = ('calculation_date',)
    search_fields = ('donation__food_type', 'donation__donor_name')
    readonly_fields = ('calculation_date',)
    
    def save_model(self, request, obj, form, change):
        """Auto-calculate CO2 savings on save"""
        super().save_model(request, obj, form, change)
        obj.calculate_co2_savings()


@admin.register(DonorDemographics)
class DonorDemographicsAdmin(admin.ModelAdmin):
    """Admin interface for DonorDemographics model"""
    list_display = ('donor_category', 'location', 'total_donations', 
                    'total_meals', 'first_donation', 'last_donation')
    list_filter = ('donor_category', 'first_donation')
    search_fields = ('location', 'age_group')


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    """Admin interface for Report model"""
    list_display = ('title', 'report_type', 'export_format', 'start_date', 
                    'end_date', 'generated_by', 'generated_at')
    list_filter = ('report_type', 'export_format', 'generated_at')
    search_fields = ('title',)
    readonly_fields = ('generated_at',)
    
    fieldsets = (
        ('Report Information', {
            'fields': ('title', 'report_type', 'export_format')
        }),
        ('Date Range', {
            'fields': ('start_date', 'end_date')
        }),
        ('Statistics', {
            'fields': ('total_donations', 'total_meals', 'total_co2_saved', 'unique_donors')
        }),
        ('Generation Info', {
            'fields': ('generated_by', 'file_path', 'generated_at')
        }),
    )
