# ServePlus - System Architecture

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend Layer                        │
│                    (React/Web Interface)                     │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTP/REST API
                         │
┌────────────────────────▼────────────────────────────────────┐
│                      Backend Layer                           │
│                  (Django REST Framework)                     │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Views/     │  │ Serializers  │  │ Permissions  │     │
│  │  ViewSets    │  │              │  │              │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         │                  │                  │              │
│         └──────────────────┼──────────────────┘              │
│                            │                                 │
│  ┌─────────────────────────▼──────────────────────────┐    │
│  │              Business Logic Layer                   │    │
│  │                    (Models)                         │    │
│  │                                                     │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────┐    │    │
│  │  │Restaurant│  │   NGO    │  │  DonorType   │    │    │
│  │  └──────────┘  └──────────┘  └──────────────┘    │    │
│  │                                                     │    │
│  │  ┌──────────────────────────────────────────┐    │    │
│  │  │         FoodDonation                     │    │    │
│  │  └──────────────────────────────────────────┘    │    │
│  └─────────────────────────┬────────────────────────┘    │
│                             │                              │
└─────────────────────────────┼──────────────────────────────┘
                              │
                              │ ORM
                              │
┌─────────────────────────────▼──────────────────────────────┐
│                      Database Layer                         │
│                    (SQLite/PostgreSQL)                      │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │ Restaurants  │  │    NGOs      │  │ Donor Types  │    │
│  │    Table     │  │    Table     │  │    Table     │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│                                                             │
│  ┌──────────────────────────────────────────────────┐     │
│  │           Food Donations Table                   │     │
│  └──────────────────────────────────────────────────┘     │
│                                                             │
│  ┌──────────────────────────────────────────────────┐     │
│  │              Users Table                         │     │
│  └──────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Model Relationships

```
┌─────────────┐
│    User     │
│  (Django)   │
└──────┬──────┘
       │
       │ added_by (FK)
       │
       ├──────────────────────┬──────────────────────┐
       │                      │                      │
       ▼                      ▼                      │
┌─────────────┐        ┌─────────────┐             │
│ Restaurant  │        │     NGO     │             │
│             │        │             │             │
│ - name      │        │ - name      │             │
│ - address   │        │ - desc      │             │
│ - contact   │        │ - address   │             │
│ - reg_id    │        │ - contact   │             │
│ - lat/lng   │        │ - license   │             │
│ - added_by  │        │ - lat/lng   │             │
│ - is_active │        │ - added_by  │             │
└──────┬──────┘        └──────┬──────┘             │
       │                      │                     │
       │                      │                     │
       │  donations (FK)      │  donations (FK)    │
       │                      │                     │
       └──────────┬───────────┘                     │
                  │                                 │
                  ▼                                 │
           ┌──────────────┐                        │
           │ FoodDonation │◄───────────────────────┘
           │              │        donor_type (FK)
           │ - donor_name │
           │ - food_type  │        ┌─────────────┐
           │ - quantity   │        │ DonorType   │
           │ - location   │        │             │
           │ - pickup     │        │ - type      │
           │ - contact    │        │ - is_active │
           │ - restaurant │────────►└─────────────┘
           │ - ngo        │
           │ - donor_type │
           │ - is_active  │
           └──────────────┘
```

---

## 🔐 Permission Flow

```
┌──────────────┐
│   Request    │
└──────┬───────┘
       │
       ▼
┌──────────────────────┐
│  Authentication      │
│  Check               │
└──────┬───────────────┘
       │
       ├─── Not Authenticated ──► 401 Unauthorized
       │
       ▼
┌──────────────────────┐
│  Permission Check    │
│                      │
│  Is Admin/Staff?     │
└──────┬───────────────┘
       │
       ├─── Yes ──────────────────┐
       │                          │
       ├─── No ───────────────────┤
       │                          │
       ▼                          ▼
┌──────────────┐         ┌──────────────┐
│ Admin Access │         │ User Access  │
│              │         │              │
│ - View ✅    │         │ - View ✅    │
│ - Create ✅  │         │ - Create ⚠️  │
│ - Edit ✅    │         │ - Edit ❌    │
│ - Delete ✅  │         │ - Delete ❌  │
└──────────────┘         └──────────────┘
       │                          │
       └────────┬─────────────────┘
                │
                ▼
         ┌──────────────┐
         │   Response   │
         └──────────────┘
```

---

## 🔄 API Request Flow

```
┌─────────────┐
│   Client    │
└──────┬──────┘
       │
       │ 1. HTTP Request
       │    (GET/POST/PUT/DELETE)
       │
       ▼
┌──────────────────────┐
│   Django URLs        │
│   (urls.py)          │
└──────┬───────────────┘
       │
       │ 2. Route to View
       │
       ▼
┌──────────────────────┐
│   View/ViewSet       │
│   (views.py)         │
└──────┬───────────────┘
       │
       │ 3. Check Permissions
       │
       ▼
┌──────────────────────┐
│   Permissions        │
│   (permissions.py)   │
└──────┬───────────────┘
       │
       │ 4. Access Model
       │
       ▼
┌──────────────────────┐
│   Model              │
│   (models.py)        │
└──────┬───────────────┘
       │
       │ 5. Database Query
       │
       ▼
┌──────────────────────┐
│   Database           │
│   (SQLite/Postgres)  │
└──────┬───────────────┘
       │
       │ 6. Return Data
       │
       ▼
┌──────────────────────┐
│   Serializer         │
│   (serializers.py)   │
└──────┬───────────────┘
       │
       │ 7. JSON Response
       │
       ▼
┌──────────────────────┐
│   Client             │
└──────────────────────┘
```

---

## 🎯 Admin Panel Flow

```
┌─────────────┐
│   Admin     │
│   Login     │
└──────┬──────┘
       │
       ▼
┌──────────────────────┐
│   Admin Panel        │
│   /admin/            │
└──────┬───────────────┘
       │
       ├──► Restaurant Admin
       │    ├─ List View
       │    ├─ Add Form
       │    ├─ Edit Form
       │    └─ Delete Confirm
       │
       ├──► NGO Admin
       │    ├─ List View
       │    ├─ Add Form
       │    ├─ Edit Form
       │    └─ Delete Confirm
       │
       ├──► DonorType Admin
       │    ├─ List View
       │    ├─ Add Form
       │    ├─ Edit Form
       │    └─ Delete Confirm
       │
       └──► FoodDonation Admin
            ├─ List View
            ├─ Add Form (All Users)
            ├─ Edit Form (Admin Only)
            └─ Delete Confirm (Admin Only)
```

---

## 📦 Component Architecture

```
Backend Components:
├── Models Layer
│   ├── Restaurant
│   ├── NGO
│   ├── DonorType
│   └── FoodDonation
│
├── Admin Layer
│   ├── AdminOnlyMixin
│   ├── RestaurantAdmin
│   ├── NGOAdmin
│   ├── DonorTypeAdmin
│   └── FoodDonationAdmin
│
├── API Layer
│   ├── Views (Class-based)
│   │   ├── DonorTypeList
│   │   ├── RestaurantList/Detail
│   │   ├── NGOList/Detail
│   │   └── FoodDonationList/Detail
│   │
│   └── ViewSets (Alternative)
│       ├── DonorTypeViewSet
│       ├── RestaurantViewSet
│       ├── NGOViewSet
│       └── FoodDonationViewSet
│
├── Serialization Layer
│   ├── DonorTypeSerializer
│   ├── RestaurantSerializer
│   ├── NGOSerializer
│   └── FoodDonationSerializer
│
└── Permission Layer
    ├── IsAdminOrReadOnly
    ├── IsAdminOnly
    └── AdminOnlyMixin
```

---

## 🔄 Data Flow Examples

### Example 1: Create Donation from Restaurant

```
1. Admin creates Restaurant in Admin Panel
   ↓
2. Restaurant saved to database
   ↓
3. User makes POST request to /api/food/
   {
     "food_type": "Rice",
     "restaurant": 1,
     ...
   }
   ↓
4. View checks authentication
   ↓
5. Serializer validates data
   ↓
6. Model validates (restaurant XOR ngo)
   ↓
7. FoodDonation created in database
   ↓
8. Serializer returns JSON response
   ↓
9. Client receives donation data
```

### Example 2: Admin Adds Restaurant

```
1. Admin logs into /admin/
   ↓
2. Navigates to Restaurant section
   ↓
3. Clicks "Add Restaurant"
   ↓
4. Fills form (name, address, lat/lng, etc.)
   ↓
5. AdminOnlyMixin checks is_staff
   ↓
6. Auto-sets added_by to current admin
   ↓
7. Restaurant saved to database
   ↓
8. Admin sees success message
   ↓
9. Restaurant appears in list view
```

### Example 3: User Views Restaurants

```
1. User makes GET request to /api/restaurants/
   ↓
2. View checks authentication
   ↓
3. Permission allows read access
   ↓
4. Query: Restaurant.objects.filter(is_active=True)
   ↓
5. Serializer converts to JSON
   ↓
6. Response includes:
   - Restaurant data
   - Location coordinates
   - Added by username
   ↓
7. Client displays restaurant list
```

---

## 🗄️ Database Schema

```sql
-- Users (Django built-in)
CREATE TABLE auth_user (
    id INTEGER PRIMARY KEY,
    username VARCHAR(150) UNIQUE,
    email VARCHAR(254),
    is_staff BOOLEAN,
    is_superuser BOOLEAN,
    ...
);

-- Donor Types
CREATE TABLE account_donortype (
    id INTEGER PRIMARY KEY,
    donor_type VARCHAR(100) UNIQUE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- Restaurants
CREATE TABLE account_restaurant (
    id INTEGER PRIMARY KEY,
    name VARCHAR(200),
    address TEXT,
    contact_number VARCHAR(15),
    registration_id VARCHAR(100) NULL,
    latitude DECIMAL(9,6),
    longitude DECIMAL(9,6),
    added_by_id INTEGER REFERENCES auth_user(id),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- NGOs
CREATE TABLE account_ngo (
    id INTEGER PRIMARY KEY,
    name VARCHAR(200),
    description TEXT,
    address TEXT,
    contact_number VARCHAR(15),
    license_registration_number VARCHAR(100),
    latitude DECIMAL(9,6),
    longitude DECIMAL(9,6),
    added_by_id INTEGER REFERENCES auth_user(id),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- Food Donations
CREATE TABLE account_fooddonation (
    id INTEGER PRIMARY KEY,
    donor_name VARCHAR(100),
    food_type VARCHAR(100),
    quantity VARCHAR(50),
    location VARCHAR(255),
    pickup_time VARCHAR(100),
    contact_number VARCHAR(15),
    description TEXT,
    restaurant_id INTEGER REFERENCES account_restaurant(id) NULL,
    ngo_id INTEGER REFERENCES account_ngo(id) NULL,
    donor_type_id INTEGER REFERENCES account_donortype(id) NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    CONSTRAINT check_restaurant_or_ngo 
        CHECK (NOT (restaurant_id IS NOT NULL AND ngo_id IS NOT NULL))
);

-- Indexes
CREATE INDEX idx_restaurant_location ON account_restaurant(latitude, longitude);
CREATE INDEX idx_ngo_location ON account_ngo(latitude, longitude);
CREATE INDEX idx_donation_restaurant ON account_fooddonation(restaurant_id);
CREATE INDEX idx_donation_ngo ON account_fooddonation(ngo_id);
CREATE INDEX idx_donation_active ON account_fooddonation(is_active, created_at);
```

---

## 🔧 Technology Stack

```
┌─────────────────────────────────────────┐
│           Technology Stack              │
├─────────────────────────────────────────┤
│                                         │
│  Backend Framework                      │
│  ├─ Django 4.2.20                      │
│  └─ Django REST Framework 3.16.0       │
│                                         │
│  Database                               │
│  ├─ SQLite (Development)               │
│  └─ PostgreSQL (Production)            │
│                                         │
│  Authentication                         │
│  ├─ Django Session Auth                │
│  └─ DRF Token Auth (Optional)          │
│                                         │
│  Additional Packages                    │
│  ├─ django-cors-headers                │
│  ├─ python-dotenv                      │
│  ├─ gunicorn (Production)              │
│  └─ psycopg2-binary                    │
│                                         │
│  Optional Enhancements                  │
│  ├─ django-import-export               │
│  ├─ django-filter                      │
│  └─ drf-spectacular                    │
│                                         │
└─────────────────────────────────────────┘
```

---

## 🚀 Deployment Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Production Setup                      │
└─────────────────────────────────────────────────────────┘

┌──────────────┐
│   Client     │
└──────┬───────┘
       │
       │ HTTPS
       │
       ▼
┌──────────────────┐
│  Load Balancer   │
│  (Nginx/Apache)  │
└──────┬───────────┘
       │
       │
       ▼
┌──────────────────┐
│   Gunicorn       │
│   (WSGI Server)  │
└──────┬───────────┘
       │
       │
       ▼
┌──────────────────┐
│   Django App     │
│   (ServePlus)    │
└──────┬───────────┘
       │
       │
       ▼
┌──────────────────┐
│   PostgreSQL     │
│   (Database)     │
└──────────────────┘
```

---

## 📊 Scalability Considerations

```
Current Architecture:
├── Single Server Setup
│   └── Suitable for: Small to medium deployments
│
Future Scalability Options:
├── Horizontal Scaling
│   ├── Multiple Django instances
│   ├── Load balancer
│   └── Shared database
│
├── Database Optimization
│   ├── Read replicas
│   ├── Connection pooling
│   └── Query optimization
│
├── Caching Layer
│   ├── Redis for session storage
│   ├── Cache frequently accessed data
│   └── API response caching
│
└── CDN Integration
    └── Static file delivery
```

---

## 🔒 Security Architecture

```
Security Layers:

1. Authentication Layer
   ├── Django session authentication
   ├── CSRF protection
   └── Password hashing (PBKDF2)

2. Authorization Layer
   ├── Permission classes
   ├── Admin-only restrictions
   └── Model-level permissions

3. Data Validation Layer
   ├── Serializer validation
   ├── Model validation
   └── Clean methods

4. Network Security
   ├── HTTPS (Production)
   ├── CORS configuration
   └── Allowed hosts

5. Database Security
   ├── SQL injection protection (ORM)
   ├── Parameterized queries
   └── Connection encryption
```

---

## 📈 Performance Optimization

```
Optimization Strategies:

1. Database Level
   ├── Indexes on frequently queried fields
   ├── select_related() for ForeignKeys
   ├── prefetch_related() for reverse relations
   └── Database connection pooling

2. Application Level
   ├── Pagination for large datasets
   ├── Lazy loading
   ├── Query optimization
   └── Efficient serialization

3. Caching (Future)
   ├── View caching
   ├── Template caching
   ├── Database query caching
   └── API response caching

4. Static Files
   ├── Compression
   ├── CDN delivery
   └── Browser caching
```

---

**This architecture is designed to be scalable, secure, and maintainable!**
