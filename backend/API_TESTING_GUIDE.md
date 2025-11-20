# ServePlus API Testing Guide

## 🚀 Quick Start

### 1. Setup and Run
```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Seed initial data (optional but recommended)
python manage.py seed_data

# Create superuser (if not using seed_data)
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

### 2. Access Points
- **API Base URL**: `http://localhost:8000/api/`
- **Admin Panel**: `http://localhost:8000/admin/`
- **Default Admin Credentials** (if using seed_data):
  - Username: `admin`
  - Password: `admin123`

---

## 📋 API Endpoints

### Authentication
All API endpoints require authentication. Use Django session authentication or token authentication.

For testing with tools like Postman or curl, you can:
1. Login via admin panel first (session-based)
2. Or implement token authentication (see below)

---

## 🔍 Donor Types API

### List All Donor Types
```bash
GET /api/donor-types/
```

**Response:**
```json
[
  {
    "id": 1,
    "donor_type": "Restaurant",
    "created_at": "2024-01-01T10:00:00Z",
    "updated_at": "2024-01-01T10:00:00Z",
    "is_active": true
  }
]
```

**cURL Example:**
```bash
curl -X GET http://localhost:8000/api/donor-types/ \
  -H "Content-Type: application/json" \
  --cookie "sessionid=YOUR_SESSION_ID"
```

---

## 🏪 Restaurants API

### List All Restaurants
```bash
GET /api/restaurants/
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Golden Palace Restaurant",
    "address": "123 Main Street, Downtown",
    "contact_number": "555-0101",
    "registration_id": "REST-001",
    "latitude": "40.712800",
    "longitude": "-74.006000",
    "added_by": 1,
    "added_by_username": "admin",
    "location": {
      "latitude": 40.7128,
      "longitude": -74.006
    },
    "created_at": "2024-01-01T10:00:00Z",
    "updated_at": "2024-01-01T10:00:00Z",
    "is_active": true
  }
]
```

### Get Restaurant Details
```bash
GET /api/restaurants/{id}/
```

**cURL Example:**
```bash
curl -X GET http://localhost:8000/api/restaurants/1/ \
  -H "Content-Type: application/json" \
  --cookie "sessionid=YOUR_SESSION_ID"
```

---

## 🤝 NGOs API

### List All NGOs
```bash
GET /api/ngos/
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Food For All Foundation",
    "description": "Dedicated to eliminating hunger in our community",
    "address": "321 Charity Lane, Community Center",
    "contact_number": "555-0201",
    "license_registration_number": "NGO-2023-001",
    "latitude": "40.748000",
    "longitude": "-73.986200",
    "added_by": 1,
    "added_by_username": "admin",
    "location": {
      "latitude": 40.748,
      "longitude": -73.9862
    },
    "created_at": "2024-01-01T10:00:00Z",
    "updated_at": "2024-01-01T10:00:00Z",
    "is_active": true
  }
]
```

### Get NGO Details
```bash
GET /api/ngos/{id}/
```

---

## 🍽️ Food Donations API

### List All Donations
```bash
GET /api/food/
```

**Query Parameters:**
- `restaurant={id}` - Filter by restaurant
- `ngo={id}` - Filter by NGO
- `donor_type={id}` - Filter by donor type

**Response:**
```json
[
  {
    "id": 1,
    "donor_name": "Golden Palace Restaurant",
    "food_type": "Cooked Rice and Curry",
    "quantity": "50 plates",
    "location": "123 Main Street, Downtown",
    "pickup_time": "6:00 PM - 8:00 PM",
    "contact_number": "555-0101",
    "description": "Fresh cooked meals from evening service",
    "restaurant": 1,
    "restaurant_name": "Golden Palace Restaurant",
    "ngo": null,
    "ngo_name": null,
    "donor_type": 1,
    "donor_type_name": "Restaurant",
    "created_at": "2024-01-01T10:00:00Z",
    "updated_at": "2024-01-01T10:00:00Z",
    "is_active": true
  }
]
```

### Create New Donation (From Restaurant)
```bash
POST /api/food/
Content-Type: application/json

{
  "food_type": "Cooked Rice",
  "quantity": "50 plates",
  "location": "123 Main St",
  "pickup_time": "6:00 PM",
  "contact_number": "1234567890",
  "description": "Fresh meals",
  "restaurant": 1,
  "donor_type": 1
}
```

**cURL Example:**
```bash
curl -X POST http://localhost:8000/api/food/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: YOUR_CSRF_TOKEN" \
  --cookie "sessionid=YOUR_SESSION_ID; csrftoken=YOUR_CSRF_TOKEN" \
  -d '{
    "food_type": "Cooked Rice",
    "quantity": "50 plates",
    "location": "123 Main St",
    "pickup_time": "6:00 PM",
    "contact_number": "1234567890",
    "restaurant": 1,
    "donor_type": 1
  }'
```

### Create New Donation (From Individual)
```bash
POST /api/food/
Content-Type: application/json

{
  "donor_name": "John Doe",
  "food_type": "Packaged Food",
  "quantity": "20 boxes",
  "location": "456 Oak Ave",
  "pickup_time": "5:00 PM",
  "contact_number": "0987654321",
  "description": "Non-perishable items",
  "donor_type": 3
}
```

### Update Donation (Admin Only)
```bash
PUT /api/food/{id}/
Content-Type: application/json

{
  "food_type": "Updated Food Type",
  "quantity": "60 plates",
  ...
}
```

### Delete Donation (Admin Only)
```bash
DELETE /api/food/{id}/
```

---

## 🧪 Testing with Python Requests

### Setup
```python
import requests

BASE_URL = "http://localhost:8000/api"
session = requests.Session()

# Login first (if using session authentication)
login_url = "http://localhost:8000/admin/login/"
session.get(login_url)  # Get CSRF token
csrftoken = session.cookies['csrftoken']

# Login
session.post(
    login_url,
    data={
        'username': 'admin',
        'password': 'admin123',
        'csrfmiddlewaretoken': csrftoken
    },
    headers={'Referer': login_url}
)
```

### Get All Restaurants
```python
response = session.get(f"{BASE_URL}/restaurants/")
restaurants = response.json()
print(restaurants)
```

### Create Donation
```python
donation_data = {
    "donor_name": "Test Donor",
    "food_type": "Test Food",
    "quantity": "10 items",
    "location": "Test Location",
    "pickup_time": "5:00 PM",
    "contact_number": "1234567890",
    "donor_type": 1
}

response = session.post(
    f"{BASE_URL}/food/",
    json=donation_data,
    headers={
        'X-CSRFToken': session.cookies['csrftoken'],
        'Referer': BASE_URL
    }
)
print(response.json())
```

---

## 🔐 Adding Token Authentication (Optional)

### 1. Install Django REST Framework Token Auth
Already included in DRF, just need to configure.

### 2. Update settings.py
```python
INSTALLED_APPS = [
    # ...
    'rest_framework.authtoken',
]

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
}
```

### 3. Run Migration
```bash
python manage.py migrate
```

### 4. Create Token for User
```python
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User

user = User.objects.get(username='admin')
token = Token.objects.create(user=user)
print(token.key)
```

### 5. Use Token in Requests
```bash
curl -X GET http://localhost:8000/api/restaurants/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

---

## 📊 Testing Scenarios

### Scenario 1: Restaurant Donates Food
```python
# 1. Get list of restaurants
restaurants = session.get(f"{BASE_URL}/restaurants/").json()
restaurant_id = restaurants[0]['id']

# 2. Get donor types
donor_types = session.get(f"{BASE_URL}/donor-types/").json()
restaurant_type = next(dt for dt in donor_types if dt['donor_type'] == 'Restaurant')

# 3. Create donation
donation = {
    "food_type": "Surplus Meals",
    "quantity": "30 portions",
    "location": restaurants[0]['address'],
    "pickup_time": "7:00 PM",
    "contact_number": restaurants[0]['contact_number'],
    "restaurant": restaurant_id,
    "donor_type": restaurant_type['id']
}

response = session.post(
    f"{BASE_URL}/food/",
    json=donation,
    headers={'X-CSRFToken': session.cookies['csrftoken']}
)
```

### Scenario 2: Individual Donates Food
```python
donation = {
    "donor_name": "Jane Smith",
    "food_type": "Canned Goods",
    "quantity": "15 cans",
    "location": "789 Pine St",
    "pickup_time": "3:00 PM",
    "contact_number": "5551234567",
    "donor_type": 3  # Individual
}

response = session.post(
    f"{BASE_URL}/food/",
    json=donation,
    headers={'X-CSRFToken': session.cookies['csrftoken']}
)
```

### Scenario 3: Filter Donations by Restaurant
```python
restaurant_id = 1
donations = session.get(
    f"{BASE_URL}/food/?restaurant={restaurant_id}"
).json()
```

---

## 🐛 Common Issues and Solutions

### Issue: 403 Forbidden
**Solution**: Ensure you're authenticated. Check session or token.

### Issue: CSRF Token Missing
**Solution**: Include CSRF token in POST/PUT/DELETE requests:
```python
headers = {
    'X-CSRFToken': session.cookies['csrftoken'],
    'Referer': BASE_URL
}
```

### Issue: Cannot link to both restaurant and NGO
**Solution**: A donation can only be linked to either a restaurant OR an NGO, not both.

### Issue: 404 Not Found
**Solution**: Check that the endpoint URL is correct and the resource exists.

---

## 📱 Postman Collection

### Import this JSON into Postman:

```json
{
  "info": {
    "name": "ServePlus API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Get Donor Types",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:8000/api/donor-types/",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8000",
          "path": ["api", "donor-types", ""]
        }
      }
    },
    {
      "name": "Get Restaurants",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:8000/api/restaurants/",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8000",
          "path": ["api", "restaurants", ""]
        }
      }
    },
    {
      "name": "Create Donation",
      "request": {
        "method": "POST",
        "header": [
          {
            "key": "Content-Type",
            "value": "application/json"
          }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n  \"donor_name\": \"Test Donor\",\n  \"food_type\": \"Test Food\",\n  \"quantity\": \"10 items\",\n  \"location\": \"Test Location\",\n  \"pickup_time\": \"5:00 PM\",\n  \"contact_number\": \"1234567890\",\n  \"donor_type\": 1\n}"
        },
        "url": {
          "raw": "http://localhost:8000/api/food/",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8000",
          "path": ["api", "food", ""]
        }
      }
    }
  ]
}
```

---

## 🎯 Next Steps

1. **Test all endpoints** using the examples above
2. **Verify permissions** - try accessing admin-only endpoints as a normal user
3. **Test validation** - try creating invalid donations (e.g., linking to both restaurant and NGO)
4. **Load test** - create multiple donations and verify performance
5. **Integration test** - test the full flow from restaurant creation to donation

---

## 📚 Additional Resources

- [Django REST Framework Documentation](https://www.django-rest-framework.org/)
- [Django Admin Documentation](https://docs.djangoproject.com/en/stable/ref/contrib/admin/)
- [Postman Documentation](https://learning.postman.com/docs/getting-started/introduction/)
