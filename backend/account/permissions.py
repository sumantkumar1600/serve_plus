"""
Permissions module for ServePlus application.

This module defines custom permissions and explains the permission structure
for Restaurant, NGO, and DonorType models.

PERMISSION STRUCTURE:
====================

1. RESTAURANT MODEL:
   - Add: Only staff/admin users
   - Edit: Only staff/admin users
   - Delete: Only staff/admin users
   - View: All authenticated users (read-only for non-staff)

2. NGO MODEL:
   - Add: Only staff/admin users
   - Edit: Only staff/admin users
   - Delete: Only staff/admin users
   - View: All authenticated users (read-only for non-staff)

3. DONOR TYPE MODEL:
   - Add: Only staff/admin users
   - Edit: Only staff/admin users
   - Delete: Only staff/admin users
   - View: All authenticated users (read-only for non-staff)

4. FOOD DONATION MODEL:
   - Add: All authenticated users
   - Edit: Only staff/admin users
   - Delete: Only staff/admin users
   - View: All authenticated users

IMPLEMENTATION:
==============

Permissions are enforced at multiple levels:

1. Django Admin Panel:
   - AdminOnlyMixin class restricts add/edit/delete to staff users
   - Implemented in admin.py

2. Django REST Framework API:
   - IsAuthenticated permission for viewing
   - IsAdminUser or manual checks for modifications
   - Implemented in views.py

3. Model Level:
   - ForeignKey fields use limit_choices_to={'is_staff': True}
   - This restricts choices in admin forms to staff users only

USAGE:
======

To check if a user can modify Restaurant/NGO/DonorType:

    if request.user.is_staff:
        # User can add/edit/delete
    else:
        # User can only view (read-only)

To create a staff user (admin):
    python manage.py createsuperuser

Or programmatically:
    from django.contrib.auth.models import User
    user = User.objects.create_user('admin', 'admin@example.com', 'password')
    user.is_staff = True
    user.is_superuser = True
    user.save()
"""

from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission class:
    - Read permissions are allowed to any authenticated user
    - Write permissions are only allowed to staff/admin users
    """
    
    def has_permission(self, request, view):
        # Read permissions for authenticated users
        if request.method in permissions.SAFE_METHODS:
            return request.user.is_authenticated
        
        # Write permissions only for staff/admin
        return request.user.is_authenticated and request.user.is_staff


class IsAdminOnly(permissions.BasePermission):
    """
    Custom permission class:
    - Only staff/admin users have any permissions
    - Normal users cannot access at all
    """
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_staff

