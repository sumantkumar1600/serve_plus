# ServePlus Backend Implementation Guide

## Overview

This guide explains the newly implemented models, admin panel functionalities, permissions, and API endpoints for the ServePlus Django project.

---

## 📋 Table of Contents

1. [Models Overview](#models-overview)
2. [Admin Panel Setup](#admin-panel-setup)
3. [Permissions System](#permissions-system)
4. [API Endpoints](#api-endpoints)
5. [Integration with FoodDonation](#integration-with-fooddonation)
6. [Best Practices](#best-practices)
7. [Usage Examples](#usage-examples)

---

## 🗄️ Models Overview

### 1. DonorType Model

Stores different types of donors (Restaurant, NGO, Individual, Organization, etc.).

**Fields:**
- `donor_type` (CharField, max_length=100, unique)
- `created_at` (DateTimeField, auto_now_add)
- `updated_at` (DateTimeField, auto_now)
- `is_active` (BooleanField, default=True)

**Access:** Only admins can add/edit/delete via admin panel.

---

### 2. Restaurant Model

Stores restaurant information with location data.

**Fields:**
- `name` (CharField, max_length=200)
- `address` (TextField)
- `contact_number` (CharField, max_length=15)
- `registration_id` (CharField, max_length=100, optional)
- `latitude` (DecimalField, max_digits=9, decimal_places=6)
- `longitude` (DecimalField, max_digits=9, decimal_places=6)
- `added_by` (ForeignKey to User, staff only)
- `created_at` (DateTimeField, auto_now_add)
- `updated_at` (DateTimeField, auto_now)
- `is_active` (BooleanField, default=True)

**Access:** Only admins can add/edit/delete via admin panel. All authenticated users can view via API.

---

### 3. NGO Model

Stores NGO information with location and license data.

**Fields:**
- `name` (CharField, max_length=200)
- `description` (TextField)
- `address` (TextField)
- `contact_number` (CharField, max_length=15)
- `license_registration_number` (CharField, max_length=100)
- `latitude` (DecimalField, max_digits=9, decimal_places=6)
- `longitude` (DecimalField, max_digits=9, decimal_places=6)
- `added_by` (ForeignKey to User, staff only)
- `created_at` (DateTimeField, auto_now_add)
- `updated_at` (DateTimeField, auto_now)
- `is_active` (BooleanField, default=True)

**Access:** Only admins can add/edit/delete via admin panel. All authenticated users can view via API.

---

### 4. FoodDonation Model (Updated)

Now supports linking to Restaurant or NGO, or can be from an individual donor.

**New Fields Added:**
- `restaurant` (ForeignKey to Restaurant, optional)
- `ngo` (ForeignKey to NGO, optional)
- `donor_type` (ForeignKey to DonorType, optional)
- `updated_at` (DateTimeField, auto_now)
- `is_active` (BooleanField, default=True)

**Existing Fields:**
- `donor_name` (CharField) - Required if not linked to restaurant/NGO
- `food_type`, `quantity`, `location`, `pickup_time`, `contact_number`, `description`
- `created_at` (DateTimeField, auto_now_add)

**Access:** All authenticated users can create/view. Only admins can edit/delete.

---

## 🔐 Admin Panel Setup

### Accessing the Admin Panel

1. Create a superuser (if not already created):
   ```bash
   python manage.py createsuperuser
   ```

2. Access admin panel at: `http://localhost:8000/admin/`

3. Login with your superuser credentials

### Admin Features

#### Restaurant Admin
- **List Display:** Name, contact, address preview, location link, status, added by, created date
- **Search:** By name, address, contact number, registration ID
- **Filters:** Active status, creation date, added by user
- **Location:** Clickable Google Maps link
- **Auto-fill:** `added_by` automatically set to current admin user

#### NGO Admin
- **List Display:** Name, contact, address preview, license number, location link, status, added by, created date
- **Search:** By name, description, address, contact number, license number
- **Filters:** Active status, creation date, added by user
- **Location:** Clickable Google Maps link
- **Auto-fill:** `added_by` automatically set to current admin user

#### DonorType Admin
- **List Display:** Donor type, active status, timestamps
- **Search:** By donor type name
- **Filters:** Active status, creation date

#### FoodDonation Admin
- **List Display:** Donation source (Restaurant/NGO/Individual), food type, quantity, location, pickup time, status
- **Search:** By donor name, food type, location, contact, restaurant name, NGO name
- **Filters:** Food type, active status, donor type, restaurant, NGO, creation date

---

## 🔒 Permissions System

### Permission Levels

#### 1. Restaurant, NGO, DonorType Models

**Admin/Staff Users:**
- ✅ Can add new entries
- ✅ Can edit existing entries
- ✅ Can delete entries
- ✅ Can view all entries

**Normal Users:**
- ❌ Cannot add entries
- ❌ Cannot edit entries
- ❌ Cannot delete entries
- ✅ Can view entries (read-only via API)

#### 2. FoodDonation Model

**Admin/Staff Users:**
- ✅ Can add donations
- ✅ Can edit donations
- ✅ Can delete donations
- ✅ Can view all donations

**Normal Users:**
- ✅ Can add donations
- ❌ Cannot edit donations
- ❌ Cannot delete donations
- ✅ Can view donations

### Implementation Details

Permissions are enforced at three levels:

1. **Django Admin Panel:** `AdminOnlyMixin` class restricts operations
2. **Django REST Framework:** Permission classes in views
3. **Model Level:** ForeignKey `limit_choices_to` restrictions

### Creating Staff Users

**Via Command Line:**
```bash
python manage.py createsuperuser
```

**Programmatically:**
```python
from django.contrib.auth.models import User

user = User.objects.create_user('admin', 'admin@example.com', 'password')
user.is_staff = True
user.is_superuser = True
user.save()
```

---

## 🌐 API Endpoints

### Base URL
All API endpoints are prefixed with `/api/`

### Authentication
All endpoints require authentication. Use Django's authentication system or JWT tokens.

### Endpoints

#### 1. Donor Types
- **GET** `/api/donor-types/` - List all active donor types (read-only)

#### 2. Restaurants
- **GET** `/api/restaurants/` - List all active restaurants (read-only)
- **GET** `/api/restaurants/<id>/` - Get restaurant details (read-only)

#### 3. NGOs
- **GET** `/api/ngos/` - List all active NGOs (read-only)
- **GET** `/api/ngos/<id>/` - Get NGO details (read-only)

#### 4. Food Donations
- **GET** `/api/food/` - List all active food donations
  - Query parameters:
    - `?restaurant=<id>` - Filter by restaurant
    - `?ngo=<id>` - Filter by NGO
    - `?donor_type=<id>` - Filter by donor type
- **POST** `/api/food/` - Create a new food donation
- **GET** `/api/food/<id>/` - Get donation details
- **PUT** `/api/food/<id>/` - Update donation (admin only)
- **DELETE** `/api/food/<id>/` - Delete donation (admin only)

---

## 🔗 Integration with FoodDonation

### Linking Donations to Restaurants/NGOs

When creating a food donation, you can link it to a Restaurant or NGO:

**Example 1: Donation from a Restaurant**
```json
{
  "restaurant": 1,
  "food_type": "Pizza",
  "quantity": "10 boxes",
  "location": "123 Main St",
  "pickup_time": "2024-01-15 18:00",
  "contact_number": "1234567890",
  "description": "Fresh pizza boxes",
  "donor_type": 1
}
```

**Example 2: Donation from an NGO**
```json
{
  "ngo": 2,
  "food_type": "Rice",
  "quantity": "50 kg",
  "location": "456 Oak Ave",
  "pickup_time": "2024-01-15 19:00",
  "contact_number": "0987654321",
  "description": "Cooked rice",
  "donor_type": 2
}
```

**Example 3: Individual Donor**
```json
{
  "donor_name": "John Doe",
  "food_type": "Sandwiches",
  "quantity": "20 pieces",
  "location": "789 Pine Rd",
  "pickup_time": "2024-01-15 20:00",
  "contact_number": "5551234567",
  "description": "Homemade sandwiches",
  "donor_type": 3
}
```

### Validation Rules

1. A donation **cannot** be linked to both a restaurant and an NGO simultaneously
2. If neither restaurant nor NGO is linked, `donor_name` is **required**
3. If restaurant or NGO is linked, `donor_name` is optional (will use restaurant/NGO name)

---

## ✅ Best Practices

### 1. Model Management

- Always use `is_active=True` for active entries
- Set `is_active=False` instead of deleting (soft delete)
- Use `added_by` to track which admin created the entry
- Keep location data (latitude/longitude) accurate for mapping features

### 2. Admin Panel Usage

- Use the search and filter features to find entries quickly
- Verify location coordinates before saving
- Use the Google Maps link to verify locations
- Keep donor types consistent (e.g., always use "Restaurant" not "Restaurants")

### 3. API Usage

- Always authenticate before making API calls
- Use query parameters for filtering instead of fetching all data
- Handle errors appropriately (404, 403, 400)
- Validate data before sending POST requests

### 4. Security

- Never expose admin credentials
- Use environment variables for sensitive data
- Regularly review staff user permissions
- Monitor admin panel access logs

### 5. Data Integrity

- Ensure restaurant/NGO entries are created before linking donations
- Validate location coordinates (latitude: -90 to 90, longitude: -180 to 180)
- Keep contact numbers in consistent format
- Use unique registration/license numbers

---

## 💡 Usage Examples

### Example 1: Adding a Restaurant via Admin Panel

1. Login to admin panel
2. Navigate to "Restaurants" → "Add Restaurant"
3. Fill in:
   - Name: "Pizza Palace"
   - Address: "123 Main Street, City, State"
   - Contact: "123-456-7890"
   - Registration ID: "REST-001" (optional)
   - Latitude: 40.7128
   - Longitude: -74.0060
   - Is Active: ✓
4. Click "Save"
5. `added_by` is automatically set to your admin user

### Example 2: Creating a Donation Linked to Restaurant (API)

```python
import requests

url = "http://localhost:8000/api/food/"
headers = {"Authorization": "Token YOUR_TOKEN"}
data = {
    "restaurant": 1,  # ID of the restaurant
    "food_type": "Pizza",
    "quantity": "10 boxes",
    "location": "123 Main St",
    "pickup_time": "2024-01-15 18:00",
    "contact_number": "1234567890",
    "description": "Fresh pizza",
    "donor_type": 1
}

response = requests.post(url, json=data, headers=headers)
print(response.json())
```

### Example 3: Filtering Donations by Restaurant

```python
import requests

url = "http://localhost:8000/api/food/?restaurant=1"
headers = {"Authorization": "Token YOUR_TOKEN"}

response = requests.get(url, headers=headers)
donations = response.json()
print(f"Found {len(donations)} donations from this restaurant")
```

### Example 4: Getting All Active Restaurants

```python
import requests

url = "http://localhost:8000/api/restaurants/"
headers = {"Authorization": "Token YOUR_TOKEN"}

response = requests.get(url, headers=headers)
restaurants = response.json()

for restaurant in restaurants:
    print(f"{restaurant['name']} - {restaurant['contact_number']}")
```

---

## 📁 Folder Structure

```
serveplus/backend/
├── account/
│   ├── __init__.py
│   ├── models.py          # All models (DonorType, Restaurant, NGO, FoodDonation)
│   ├── admin.py           # Admin panel configurations
│   ├── serializers.py     # DRF serializers
│   ├── views.py           # API views with permissions
│   ├── permissions.py    # Custom permission classes
│   ├── urls.py            # (if separate URL file)
│   └── migrations/
│       └── 0005_*.py      # Migration file
├── serveplus/
│   ├── settings.py
│   └── urls.py            # Main URL configuration
└── manage.py
```

---

## 🚀 Next Steps

1. **Run Migrations:**
   ```bash
   python manage.py migrate
   ```

2. **Create Initial Data:**
   - Create a superuser
   - Add some DonorTypes via admin panel
   - Add some Restaurants and NGOs
   - Test creating donations linked to them

3. **Test API Endpoints:**
   - Use Postman or curl to test all endpoints
   - Verify permissions work correctly
   - Test filtering and search features

4. **Optional Enhancements:**
   - Install `django-import-export` for CSV import/export
   - Add pagination to API endpoints
   - Add more filtering options
   - Implement location-based search (using GeoDjango)

---

## 📝 Notes

- All timestamps are automatically managed (created_at, updated_at)
- The `is_active` field allows soft deletion
- Location coordinates use DecimalField for precision
- Foreign keys use `on_delete=models.SET_NULL` to preserve data integrity
- Indexes are created on frequently queried fields for performance

---

## 🆘 Troubleshooting

### Issue: Cannot add Restaurant/NGO in admin panel
**Solution:** Ensure you're logged in as a staff user (`is_staff=True`)

### Issue: API returns 403 Forbidden
**Solution:** Check that you're authenticated and have proper permissions

### Issue: Migration errors
**Solution:** 
1. Check for conflicting migrations
2. Ensure all dependencies are installed
3. Try: `python manage.py migrate --run-syncdb`

### Issue: Location not showing on map
**Solution:** Verify latitude/longitude are valid decimal numbers

---

## 📞 Support

For issues or questions, refer to:
- Django Admin Documentation: https://docs.djangoproject.com/en/stable/ref/contrib/admin/
- Django REST Framework: https://www.django-rest-framework.org/
- Django Permissions: https://docs.djangoproject.com/en/stable/topics/auth/

---

**Last Updated:** 2024
**Version:** 1.0

