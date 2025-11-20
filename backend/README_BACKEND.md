# ServePlus Backend

A Django REST Framework backend for managing food donations, restaurants, NGOs, and donor types.

---

## 🎯 Features

### ✅ Implemented Features

1. **Admin-Only Models**
   - Restaurant management (admin-only add/edit/delete)
   - NGO management (admin-only add/edit/delete)
   - Donor Type management (admin-only add/edit/delete)
   - All users can view (read-only for non-admin)

2. **Food Donation System**
   - Link donations to Restaurants or NGOs
   - Support for individual donors
   - Categorize by donor type
   - All users can create donations
   - Only admins can edit/delete donations

3. **Location-Based Features**
   - Latitude/longitude storage for restaurants and NGOs
   - Google Maps integration in admin panel
   - Ready for proximity-based searches

4. **Admin Panel Enhancements**
   - Custom list displays with search and filters
   - Clickable Google Maps links
   - Auto-populated fields (added_by, timestamps)
   - Organized fieldsets
   - Validation and error handling

5. **RESTful API**
   - Complete CRUD operations
   - Permission-based access control
   - Filtering and search capabilities
   - Comprehensive serializers

---

## 📁 Project Structure

```
backend/
├── account/                      # Main application
│   ├── migrations/              # Database migrations
│   ├── management/              # Custom management commands
│   │   └── commands/
│   │       └── seed_data.py    # Data seeding command
│   ├── admin.py                # Admin panel configuration
│   ├── models.py               # Database models
│   ├── serializers.py          # DRF serializers
│   ├── views.py                # API views (class-based)
│   ├── viewsets.py             # API viewsets (alternative)
│   ├── permissions.py          # Custom permissions
│   ├── urls_viewsets.py        # Router-based URLs (alternative)
│   └── tests.py                # Unit tests
├── serveplus/                   # Project settings
│   ├── settings.py             # Django settings
│   ├── urls.py                 # URL configuration
│   └── wsgi.py                 # WSGI configuration
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── ADMIN_FEATURES_GUIDE.md     # Admin features documentation
├── API_TESTING_GUIDE.md        # API testing guide
└── README_BACKEND.md           # This file
```

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+
- pip
- virtualenv (recommended)

### 2. Installation

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Setup

```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Seed initial data (creates admin user and sample data)
python manage.py seed_data

# OR create superuser manually
python manage.py createsuperuser
```

### 4. Run Development Server

```bash
python manage.py runserver
```

The server will start at `http://localhost:8000/`

### 5. Access Admin Panel

Navigate to `http://localhost:8000/admin/`

**Default credentials** (if using seed_data):
- Username: `admin`
- Password: `admin123`

---

## 📚 Documentation

### Available Documentation Files

1. **ADMIN_FEATURES_GUIDE.md** - Complete guide to admin panel features
   - Model descriptions
   - Permission structure
   - Admin panel usage
   - Best practices

2. **API_TESTING_GUIDE.md** - API testing and usage guide
   - All API endpoints
   - Request/response examples
   - cURL and Python examples
   - Postman collection

3. **IMPLEMENTATION_GUIDE.md** - Implementation details (if exists)

4. **QUICK_START.md** - Quick start guide (if exists)

---

## 🔌 API Endpoints

### Base URL: `http://localhost:8000/api/`

| Endpoint | Method | Description | Permission |
|----------|--------|-------------|------------|
| `/donor-types/` | GET | List all donor types | Authenticated |
| `/restaurants/` | GET | List all restaurants | Authenticated |
| `/restaurants/{id}/` | GET | Get restaurant details | Authenticated |
| `/ngos/` | GET | List all NGOs | Authenticated |
| `/ngos/{id}/` | GET | Get NGO details | Authenticated |
| `/food/` | GET | List all donations | Authenticated |
| `/food/` | POST | Create donation | Authenticated |
| `/food/{id}/` | GET | Get donation details | Authenticated |
| `/food/{id}/` | PUT | Update donation | Admin Only |
| `/food/{id}/` | DELETE | Delete donation | Admin Only |

See **API_TESTING_GUIDE.md** for detailed examples.

---

## 🗄️ Database Models

### DonorType
- `donor_type` - Type name (Restaurant, NGO, Individual, etc.)
- `is_active` - Active status
- Timestamps

### Restaurant
- `name` - Restaurant name
- `address` - Full address
- `contact_number` - Contact phone
- `registration_id` - Optional registration ID
- `latitude`, `longitude` - Location coordinates
- `added_by` - Admin who added (auto-set)
- `is_active` - Active status
- Timestamps

### NGO
- `name` - NGO name
- `description` - Mission/description
- `address` - Full address
- `contact_number` - Contact phone
- `license_registration_number` - License/registration number
- `latitude`, `longitude` - Location coordinates
- `added_by` - Admin who added (auto-set)
- `is_active` - Active status
- Timestamps

### FoodDonation
- `donor_name` - Donor name (for individuals)
- `food_type` - Type of food
- `quantity` - Quantity description
- `location` - Pickup location
- `pickup_time` - Pickup time window
- `contact_number` - Contact phone
- `description` - Additional details
- `restaurant` - Link to Restaurant (optional)
- `ngo` - Link to NGO (optional)
- `donor_type` - Link to DonorType
- `is_active` - Active status
- Timestamps

---

## 🔐 Permissions

### Model-Level Permissions

| Model | View | Add | Edit | Delete |
|-------|------|-----|------|--------|
| Restaurant | All Users | Admin Only | Admin Only | Admin Only |
| NGO | All Users | Admin Only | Admin Only | Admin Only |
| DonorType | All Users | Admin Only | Admin Only | Admin Only |
| FoodDonation | All Users | All Users | Admin Only | Admin Only |

### Implementation
- **Admin Panel**: `AdminOnlyMixin` class in `admin.py`
- **API**: Permission classes in `views.py` and `permissions.py`
- **Model**: `limit_choices_to` on ForeignKey fields

---

## 🛠️ Management Commands

### seed_data
Seeds the database with initial data for testing.

```bash
python manage.py seed_data
```

Creates:
- Admin user (username: admin, password: admin123)
- 6 donor types
- 3 sample restaurants
- 3 sample NGOs
- 4 sample food donations

---

## 🧪 Testing

### Run Tests
```bash
python manage.py test
```

### Manual Testing
See **API_TESTING_GUIDE.md** for comprehensive testing examples.

### Test with Python
```python
import requests

session = requests.Session()
# Login and test endpoints
# See API_TESTING_GUIDE.md for full examples
```

---

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the backend directory:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Settings
Key settings in `serveplus/settings.py`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    # ...
    'rest_framework',
    'corsheaders',
    'account',
]

CORS_ALLOW_ALL_ORIGINS = True  # For development only

REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}
```

---

## 📦 Optional Enhancements

### 1. Import/Export Support
```bash
pip install django-import-export
```

Add to `INSTALLED_APPS`:
```python
INSTALLED_APPS = [
    # ...
    'import_export',
]
```

Uncomment import/export code in `admin.py`.

### 2. Advanced Filtering
```bash
pip install django-filter
```

Add to `INSTALLED_APPS` and configure in views.

### 3. API Documentation (Swagger)
```bash
pip install drf-spectacular
```

Configure in settings and add to URLs.

### 4. ViewSet-Based API
To use the ViewSet-based API (more RESTful):

In `serveplus/urls.py`:
```python
from django.contrib import admin
from django.urls import path, include
from account.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('api/', include('account.urls_viewsets')),
]
```

This provides additional endpoints like:
- `/api/restaurants/nearby/?lat=X&lng=Y`
- `/api/donations/statistics/`
- `/api/restaurants/{id}/donations/`

---

## 🐛 Troubleshooting

### Issue: Migrations not applying
```bash
python manage.py migrate --run-syncdb
```

### Issue: Admin panel not accessible
Ensure you've created a superuser:
```bash
python manage.py createsuperuser
```

### Issue: CORS errors
Check `CORS_ALLOW_ALL_ORIGINS` in settings.py or configure specific origins.

### Issue: Permission denied
Ensure you're logged in as admin for admin-only operations.

---

## 📈 Performance Optimization

### Database Indexes
Models include indexes on:
- Location fields (latitude, longitude)
- Active status fields
- Foreign key relationships

### Query Optimization
- Use `select_related()` for ForeignKey fields
- Use `prefetch_related()` for reverse relationships
- Filter by `is_active=True` to exclude soft-deleted records

---

## 🔒 Security Best Practices

1. **Never commit sensitive data**
   - Use environment variables for secrets
   - Add `.env` to `.gitignore`

2. **Use strong passwords**
   - Especially for admin accounts

3. **Keep dependencies updated**
   ```bash
   pip list --outdated
   pip install --upgrade package-name
   ```

4. **Disable DEBUG in production**
   ```python
   DEBUG = False
   ```

5. **Configure ALLOWED_HOSTS**
   ```python
   ALLOWED_HOSTS = ['yourdomain.com']
   ```

---

## 🚀 Deployment

### Production Checklist
- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use environment variables for secrets
- [ ] Set up proper database (PostgreSQL recommended)
- [ ] Configure static files serving
- [ ] Set up HTTPS
- [ ] Configure CORS properly
- [ ] Run `python manage.py collectstatic`
- [ ] Use gunicorn or similar WSGI server

### Example with Gunicorn
```bash
gunicorn serveplus.wsgi:application --bind 0.0.0.0:8000
```

---

## 📞 Support

For issues or questions:
1. Check documentation files
2. Review Django/DRF documentation
3. Check application logs
4. Create an issue in the repository

---

## 📝 License

See LICENSE file in the project root.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write/update tests
5. Submit a pull request

---

## 📅 Changelog

### Version 1.0.0 (Current)
- Initial release
- Restaurant, NGO, and DonorType models
- Admin-only permissions
- Food donation system
- RESTful API
- Admin panel customizations
- Location-based features
- Comprehensive documentation
