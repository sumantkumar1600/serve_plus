# ServePlus - Quick Reference Card

## 🚀 Setup (30 seconds)

```bash
cd backend
python setup.py
python manage.py runserver
```

**Access**: http://localhost:8000/admin/ (admin/admin123)

---

## 📋 Key Features

| Feature | Status | Access |
|---------|--------|--------|
| Restaurant Management | ✅ | Admin Only |
| NGO Management | ✅ | Admin Only |
| Donor Types | ✅ | Admin Only |
| Food Donations | ✅ | All Users (Create), Admin (Edit/Delete) |
| Location Tracking | ✅ | Google Maps Integration |
| RESTful API | ✅ | Authenticated Users |

---

## 🔌 API Endpoints

```
GET    /api/donor-types/           # List donor types
GET    /api/restaurants/           # List restaurants
GET    /api/restaurants/{id}/      # Restaurant details
GET    /api/ngos/                  # List NGOs
GET    /api/ngos/{id}/             # NGO details
GET    /api/food/                  # List donations
POST   /api/food/                  # Create donation
GET    /api/food/{id}/             # Donation details
PUT    /api/food/{id}/             # Update (admin only)
DELETE /api/food/{id}/             # Delete (admin only)
```

---

## 💻 Common Commands

```bash
# Setup
python manage.py migrate              # Apply migrations
python manage.py seed_data            # Seed sample data
python manage.py createsuperuser      # Create admin

# Development
python manage.py runserver            # Start server
python manage.py shell                # Django shell
python manage.py test                 # Run tests

# Database
python manage.py makemigrations       # Create migrations
python manage.py dbshell              # Database shell
```

---

## 📊 Models

### Restaurant
```python
name, address, contact_number, registration_id (optional)
latitude, longitude, added_by, is_active
created_at, updated_at
```

### NGO
```python
name, description, address, contact_number
license_registration_number, latitude, longitude
added_by, is_active, created_at, updated_at
```

### DonorType
```python
donor_type, is_active, created_at, updated_at
```

### FoodDonation
```python
donor_name, food_type, quantity, location
pickup_time, contact_number, description
restaurant (FK), ngo (FK), donor_type (FK)
is_active, created_at, updated_at
```

---

## 🔐 Permissions

| Action | Restaurant/NGO/DonorType | FoodDonation |
|--------|-------------------------|--------------|
| View | All Users | All Users |
| Create | Admin Only | All Users |
| Edit | Admin Only | Admin Only |
| Delete | Admin Only | Admin Only |

---

## 📝 Create Donation Examples

### From Restaurant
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

### From Individual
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

## 📚 Documentation

| File | Purpose |
|------|---------|
| `ADMIN_FEATURES_GUIDE.md` | Admin panel guide |
| `API_TESTING_GUIDE.md` | API testing examples |
| `README_BACKEND.md` | Complete backend docs |
| `FEATURES_SUMMARY.md` | Feature overview |
| `QUICK_REFERENCE.md` | This file |

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Can't access admin | `python manage.py createsuperuser` |
| Migrations not applying | `python manage.py migrate --run-syncdb` |
| CORS errors | Check `CORS_ALLOW_ALL_ORIGINS` in settings |
| Permission denied | Login as admin for admin-only operations |
| 403 Forbidden | Ensure you're authenticated |

---

## 🎯 Quick Test

```bash
# 1. Setup
cd backend
python setup.py

# 2. Start server
python manage.py runserver

# 3. Open browser
# Admin: http://localhost:8000/admin/
# API: http://localhost:8000/api/restaurants/

# 4. Login with: admin / admin123
```

---

## 📦 Optional Enhancements

```bash
# Import/Export
pip install django-import-export

# Advanced Filtering
pip install django-filter

# API Documentation
pip install drf-spectacular
```

---

## 🔧 Production Checklist

- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use environment variables
- [ ] Set up PostgreSQL
- [ ] Configure static files
- [ ] Set up HTTPS
- [ ] Run `collectstatic`
- [ ] Use gunicorn

---

## 📞 Quick Links

- **Admin Panel**: http://localhost:8000/admin/
- **API Root**: http://localhost:8000/api/
- **Django Docs**: https://docs.djangoproject.com/
- **DRF Docs**: https://www.django-rest-framework.org/

---

## 💡 Pro Tips

1. Use `seed_data` for quick testing
2. Check admin panel for visual management
3. Use API for programmatic access
4. Enable import/export for bulk operations
5. Use ViewSets for more RESTful API
6. Check logs for debugging
7. Use `is_active=False` instead of deleting

---

**Need more details? Check the comprehensive documentation files!**
