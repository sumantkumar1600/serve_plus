# ServePlus - Quick Start Guide

## ✅ What Has Been Implemented

### 1. Models Created
- ✅ **DonorType** - Stores donor types (Restaurant, NGO, Individual, etc.)
- ✅ **Restaurant** - Stores restaurant information with location
- ✅ **NGO** - Stores NGO information with license and location
- ✅ **FoodDonation** - Updated to link with Restaurant/NGO

### 2. Admin Panel Features
- ✅ Only admins can add/edit/delete Restaurants, NGOs, and DonorTypes
- ✅ Normal users have read-only access
- ✅ Custom list displays with search and filters
- ✅ Google Maps links for locations
- ✅ Auto-fill for `added_by` field

### 3. Permissions
- ✅ AdminOnlyMixin for restricting admin operations
- ✅ API-level permissions implemented
- ✅ Model-level restrictions via ForeignKey limits

### 4. API Endpoints
- ✅ `/api/donor-types/` - List donor types
- ✅ `/api/restaurants/` - List restaurants
- ✅ `/api/restaurants/<id>/` - Restaurant details
- ✅ `/api/ngos/` - List NGOs
- ✅ `/api/ngos/<id>/` - NGO details
- ✅ `/api/food/` - List/create donations (with filtering)
- ✅ `/api/food/<id>/` - Donation details/update/delete

### 5. Serializers
- ✅ All models have proper serializers
- ✅ Read-only fields configured
- ✅ Validation for Restaurant/NGO linking

---

## 🚀 Getting Started

### Step 1: Run Migrations
```bash
cd serveplus/backend
python manage.py migrate
```

### Step 2: Create Admin User (if not exists)
```bash
python manage.py createsuperuser
```

### Step 3: Access Admin Panel
1. Start server: `python manage.py runserver`
2. Go to: `http://localhost:8000/admin/`
3. Login with your superuser credentials

### Step 4: Add Initial Data
1. **Add Donor Types:**
   - Go to "Donor Types" → "Add Donor Type"
   - Add: "Restaurant", "NGO", "Individual", "Organization"

2. **Add Restaurants:**
   - Go to "Restaurants" → "Add Restaurant"
   - Fill in details including location (latitude/longitude)

3. **Add NGOs:**
   - Go to "NGOs" → "Add NGO"
   - Fill in details including license number and location

### Step 5: Test API Endpoints
```bash
# Get all restaurants
curl http://localhost:8000/api/restaurants/

# Get all NGOs
curl http://localhost:8000/api/ngos/

# Create a donation linked to restaurant
curl -X POST http://localhost:8000/api/food/ \
  -H "Content-Type: application/json" \
  -d '{
    "restaurant": 1,
    "food_type": "Pizza",
    "quantity": "10 boxes",
    "location": "123 Main St",
    "pickup_time": "2024-01-15 18:00",
    "contact_number": "1234567890"
  }'
```

---

## 📋 Key Features

### Admin-Only Operations
- ✅ Adding Restaurants
- ✅ Editing Restaurants
- ✅ Deleting Restaurants
- ✅ Adding NGOs
- ✅ Editing NGOs
- ✅ Deleting NGOs
- ✅ Managing Donor Types

### User Operations
- ✅ Viewing Restaurants (read-only)
- ✅ Viewing NGOs (read-only)
- ✅ Viewing Donor Types (read-only)
- ✅ Creating Food Donations
- ✅ Viewing Food Donations
- ❌ Cannot edit/delete donations (admin only)

---

## 📁 Files Modified/Created

### Modified Files:
- `account/models.py` - Added new models and updated FoodDonation
- `account/admin.py` - Complete admin panel setup
- `account/serializers.py` - Added serializers for new models
- `account/views.py` - Added API views with permissions
- `serveplus/urls.py` - Added new API endpoints

### New Files:
- `account/permissions.py` - Custom permission classes
- `account/migrations/0005_*.py` - Migration file
- `IMPLEMENTATION_GUIDE.md` - Comprehensive documentation
- `QUICK_START.md` - This file

---

## 🔍 Testing Checklist

- [ ] Run migrations successfully
- [ ] Create superuser and login to admin
- [ ] Add a DonorType via admin panel
- [ ] Add a Restaurant via admin panel
- [ ] Add an NGO via admin panel
- [ ] Verify normal users cannot add/edit/delete (test via API)
- [ ] Create a donation linked to a restaurant via API
- [ ] Create a donation linked to an NGO via API
- [ ] Create a donation from individual donor via API
- [ ] Test filtering donations by restaurant/NGO
- [ ] Verify location links work in admin panel

---

## 📚 Documentation

For detailed information, see:
- **IMPLEMENTATION_GUIDE.md** - Complete implementation details
- **permissions.py** - Permission system documentation

---

## ⚠️ Important Notes

1. **Location Coordinates:** Use decimal format (e.g., 40.7128, -74.0060)
2. **Permissions:** Only staff users (`is_staff=True`) can modify Restaurant/NGO/DonorType
3. **Validation:** A donation cannot be linked to both restaurant and NGO
4. **Soft Delete:** Use `is_active=False` instead of deleting records

---

## 🆘 Common Issues

**Issue:** Cannot add Restaurant in admin
- **Fix:** Ensure you're logged in as staff user

**Issue:** API returns 403
- **Fix:** Check authentication and user permissions

**Issue:** Migration errors
- **Fix:** Run `python manage.py migrate --run-syncdb`

---

**Ready to use!** 🎉

