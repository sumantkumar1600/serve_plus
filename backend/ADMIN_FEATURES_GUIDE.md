# ServePlus Admin Features Guide

## Overview
This guide explains the admin-only features implemented in ServePlus for managing Restaurants, NGOs, and Donor Types.

---

## 🎯 Features Implemented

### 1. **Admin-Only Models**
The following models can ONLY be added, edited, or deleted by admin/staff users:
- ✅ **Restaurant** - Food donation sources
- ✅ **NGO** - Non-profit organizations
- ✅ **DonorType** - Categories of donors (Restaurant, NGO, Individual, Organization, etc.)

Normal users have **read-only access** to these models.

### 2. **Model Fields**

#### Restaurant Model
```python
- name (CharField)
- address (TextField)
- contact_number (CharField)
- registration_id (CharField, optional)
- latitude (DecimalField)
- longitude (DecimalField)
- added_by (ForeignKey to User - auto-set to admin)
- created_at (DateTimeField - auto)
- updated_at (DateTimeField - auto)
- is_active (BooleanField)
```

#### NGO Model
```python
- name (CharField)
- description (TextField)
- address (TextField)
- contact_number (CharField)
- license_registration_number (CharField)
- latitude (DecimalField)
- longitude (DecimalField)
- added_by (ForeignKey to User - auto-set to admin)
- created_at (DateTimeField - auto)
- updated_at (DateTimeField - auto)
- is_active (BooleanField)
```

#### DonorType Model
```python
- donor_type (CharField, unique)
- created_at (DateTimeField - auto)
- updated_at (DateTimeField - auto)
- is_active (BooleanField)
```

#### FoodDonation Model (Enhanced)
```python
- donor_name (CharField)
- food_type (CharField)
- quantity (CharField)
- location (CharField)
- pickup_time (CharField)
- contact_number (CharField)
- description (TextField)
- restaurant (ForeignKey to Restaurant, optional)
- ngo (ForeignKey to NGO, optional)
- donor_type (ForeignKey to DonorType, optional)
- created_at (DateTimeField - auto)
- updated_at (DateTimeField - auto)
- is_active (BooleanField)
```

---

## 🔐 Permission Structure

### Admin Panel Permissions
| Model | View | Add | Edit | Delete |
|-------|------|-----|------|--------|
| Restaurant | ✅ All Users | ⚠️ Admin Only | ⚠️ Admin Only | ⚠️ Admin Only |
| NGO | ✅ All Users | ⚠️ Admin Only | ⚠️ Admin Only | ⚠️ Admin Only |
| DonorType | ✅ All Users | ⚠️ Admin Only | ⚠️ Admin Only | ⚠️ Admin Only |
| FoodDonation | ✅ All Users | ✅ All Users | ⚠️ Admin Only | ⚠️ Admin Only |

### API Permissions
| Endpoint | Method | Permission |
|----------|--------|------------|
| `/api/restaurants/` | GET | Authenticated Users |
| `/api/restaurants/<id>/` | GET | Authenticated Users |
| `/api/ngos/` | GET | Authenticated Users |
| `/api/ngos/<id>/` | GET | Authenticated Users |
| `/api/donor-types/` | GET | Authenticated Users |
| `/api/food/` | GET | Authenticated Users |
| `/api/food/` | POST | Authenticated Users |
| `/api/food/<id>/` | GET | Authenticated Users |
| `/api/food/<id>/` | PUT | Admin Only |
| `/api/food/<id>/` | DELETE | Admin Only |

---

## 🚀 Getting Started

### 1. Create Admin User
```bash
cd backend
python manage.py createsuperuser
```

### 2. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Start Development Server
```bash
python manage.py runserver
```

### 4. Access Admin Panel
Navigate to: `http://localhost:8000/admin/`

---

## 📋 Admin Panel Features

### Restaurant Admin
- **List View**: Shows name, contact, address preview, location link, status, added by, created date
- **Search**: By name, address, contact number, registration ID
- **Filters**: By active status, creation date, added by user
- **Location Display**: Clickable Google Maps link
- **Auto-fill**: `added_by` field automatically set to current admin user

### NGO Admin
- **List View**: Shows name, contact, address preview, license number, location link, status, added by, created date
- **Search**: By name, description, address, contact number, license number
- **Filters**: By active status, creation date, added by user
- **Location Display**: Clickable Google Maps link
- **Auto-fill**: `added_by` field automatically set to current admin user

### DonorType Admin
- **List View**: Shows donor type, active status, timestamps
- **Search**: By donor type name
- **Filters**: By active status, creation date

### FoodDonation Admin
- **List View**: Shows donation source (Restaurant/NGO/Individual), food type, quantity, location, pickup time
- **Search**: By donor name, food type, location, contact, restaurant name, NGO name
- **Filters**: By food type, active status, donor type, creation date, restaurant, NGO
- **Donation Source Display**: Shows whether donation is from Restaurant, NGO, or Individual

---

## 🔗 Integration with Donations

### Linking Donations to Restaurants/NGOs

When creating a food donation, you can:

1. **Link to Restaurant**: Set the `restaurant` field
2. **Link to NGO**: Set the `ngo` field
3. **Individual Donor**: Leave both `restaurant` and `ngo` as null, provide `donor_name`

**Validation**: A donation cannot be linked to both a restaurant AND an NGO simultaneously.

### Example API Usage

#### Create Donation from Restaurant
```json
POST /api/food/
{
  "food_type": "Cooked Rice",
  "quantity": "50 plates",
  "location": "123 Main St",
  "pickup_time": "6:00 PM",
  "contact_number": "1234567890",
  "restaurant": 1,
  "donor_type": 1
}
```

#### Create Donation from Individual
```json
POST /api/food/
{
  "donor_name": "John Doe",
  "food_type": "Packaged Food",
  "quantity": "20 boxes",
  "location": "456 Oak Ave",
  "pickup_time": "5:00 PM",
  "contact_number": "0987654321",
  "donor_type": 3
}
```

---

## 🛠️ Best Practices

### 1. **Data Integrity**
- Always set `is_active=True` for active entries
- Use `is_active=False` instead of deleting records (soft delete)
- Maintain accurate location coordinates for mapping features

### 2. **Security**
- Never share admin credentials
- Use strong passwords for admin accounts
- Regularly review admin user list
- Use Django's built-in permission system

### 3. **Data Entry**
- Verify restaurant/NGO details before adding
- Ensure registration IDs and license numbers are accurate
- Double-check location coordinates
- Use consistent naming conventions

### 4. **Maintenance**
- Regularly review and update inactive entries
- Monitor donation patterns by restaurant/NGO
- Keep contact information up to date

---

## 📊 Optional: Import/Export Support

To enable bulk import/export of Restaurant and NGO data:

### 1. Install django-import-export
```bash
pip install django-import-export
```

### 2. Add to INSTALLED_APPS
```python
# settings.py
INSTALLED_APPS = [
    # ...
    'import_export',
    # ...
]
```

### 3. Uncomment Import/Export Code
In `account/admin.py`, uncomment the import/export section at the bottom.

### 4. Use in Admin Panel
- Export data as CSV, Excel, or JSON
- Import bulk data from spreadsheets
- Useful for migrating data or bulk updates

---

## 🔍 Querying Data

### Django ORM Examples

```python
# Get all active restaurants
restaurants = Restaurant.objects.filter(is_active=True)

# Get restaurants added by specific admin
admin_user = User.objects.get(username='admin')
restaurants = Restaurant.objects.filter(added_by=admin_user)

# Get donations from a specific restaurant
restaurant = Restaurant.objects.get(id=1)
donations = restaurant.donations.filter(is_active=True)

# Get all NGOs in a specific area (within 0.1 degree radius)
ngos = NGO.objects.filter(
    latitude__range=(lat-0.1, lat+0.1),
    longitude__range=(lng-0.1, lng+0.1),
    is_active=True
)

# Get donation statistics by donor type
from django.db.models import Count
stats = FoodDonation.objects.values('donor_type__donor_type').annotate(
    count=Count('id')
)
```

---

## 🐛 Troubleshooting

### Issue: Cannot add Restaurant/NGO in admin panel
**Solution**: Ensure you're logged in as a staff/superuser account.

### Issue: Location not showing on map
**Solution**: Verify latitude and longitude are valid decimal values.

### Issue: Donation validation error
**Solution**: Ensure you're not linking a donation to both restaurant AND NGO.

### Issue: API returns 403 Forbidden
**Solution**: Check that you're authenticated and have proper permissions.

---

## 📞 Support

For issues or questions:
1. Check this documentation
2. Review Django admin documentation
3. Check application logs
4. Contact system administrator

---

## 📝 Changelog

### Version 1.0 (Current)
- ✅ Restaurant model with location support
- ✅ NGO model with license tracking
- ✅ DonorType model for categorization
- ✅ Admin-only permissions
- ✅ Enhanced FoodDonation model with relationships
- ✅ API endpoints with proper permissions
- ✅ Admin panel customizations
- ✅ Location-based features (Google Maps integration)
- ✅ Comprehensive validation

---

## 🎓 Additional Resources

- [Django Admin Documentation](https://docs.djangoproject.com/en/stable/ref/contrib/admin/)
- [Django Permissions](https://docs.djangoproject.com/en/stable/topics/auth/default/#permissions-and-authorization)
- [Django REST Framework Permissions](https://www.django-rest-framework.org/api-guide/permissions/)
- [Google Maps API](https://developers.google.com/maps/documentation)
