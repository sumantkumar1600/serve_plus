# 🍽️ ServePlus - Food Donation Management System

A comprehensive Django-based platform for managing food donations, connecting restaurants, NGOs, and individual donors to fight food waste and hunger.

![Django](https://img.shields.io/badge/Django-4.2.20-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![DRF](https://img.shields.io/badge/DRF-3.16.0-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🌟 Features

### Core Features
- ✅ **Restaurant Management** - Admin-only CRUD for registered restaurants
- ✅ **NGO Management** - Admin-only CRUD for registered NGOs
- ✅ **Food Donation System** - Track and manage food donations
- ✅ **User Authentication** - Simple login/registration system
- ✅ **Location Tracking** - GPS coordinates with Google Maps integration

### Gamification
- 🏆 **12 Badges** - Earn badges for donations (Bronze → Platinum)
- ⭐ **Level System** - Level up as you earn points
- 🏅 **Leaderboard** - Compete with other donors
- 🎯 **Achievements** - Track milestones and accomplishments
- 🔥 **Streak Tracking** - Consecutive day donation tracking

### Analytics
- 📊 **Dashboard** - Comprehensive analytics overview
- 📈 **Time-Series Data** - Track donations over time
- 🗺️ **Geographic Heatmap** - Visualize donation hotspots
- 🌍 **Carbon Savings** - Calculate environmental impact (CO₂ saved)
- 📑 **Export Reports** - Generate CSV/JSON reports
- 👥 **Demographics** - Analyze donor patterns

### Admin Panel
- 🔐 **Secure Access** - Admin-only model management
- 🔍 **Advanced Search** - Search across all fields
- 🎨 **Custom UI** - Enhanced admin interface
- 📍 **Map Integration** - Clickable Google Maps links
- 📊 **Statistics** - View counts and analytics

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/serveplus.git
cd serveplus
```

2. **Navigate to backend**
```bash
cd backend
```

3. **Create virtual environment**
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Run migrations**
```bash
python manage.py migrate
```

6. **Seed sample data**
```bash
python manage.py seed_data
python manage.py seed_gamification
```

7. **Start the server**
```bash
python manage.py runserver
```

8. **Access the application**
- Home: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- Login: admin / admin123

---

## 📁 Project Structure

```
serveplus/
├── backend/
│   ├── account/                    # Main application
│   │   ├── management/
│   │   │   └── commands/
│   │   │       ├── seed_data.py           # Seed initial data
│   │   │       └── seed_gamification.py   # Seed badges & profiles
│   │   ├── migrations/             # Database migrations
│   │   ├── admin.py               # Admin panel configuration
│   │   ├── models.py              # Database models
│   │   ├── views.py               # Main views
│   │   ├── web_views.py           # HTML page views
│   │   ├── auth_views.py          # Authentication views
│   │   ├── gamification_views.py  # Gamification API
│   │   ├── analytics_views.py     # Analytics API
│   │   ├── serializers.py         # DRF serializers
│   │   └── permissions.py         # Custom permissions
│   ├── serveplus/                 # Project settings
│   │   ├── settings.py
│   │   └── urls.py
│   ├── manage.py
│   ├── requirements.txt
│   └── db.sqlite3
├── docs/                          # Documentation
│   ├── ADMIN_FEATURES_GUIDE.md
│   ├── API_TESTING_GUIDE.md
│   ├── GAMIFICATION_ANALYTICS_GUIDE.md
│   └── USER_AUTHENTICATION_GUIDE.md
├── .gitignore
└── README.md
```

---

## 🔌 API Endpoints

### Authentication
```
POST   /login/                    # User login
POST   /register/                 # User registration
GET    /logout/                   # User logout
GET    /profile/                  # User profile
```

### Data Pages (HTML)
```
GET    /restaurants/              # View all restaurants
GET    /ngos/                     # View all NGOs
GET    /donations/                # View all donations
```

### API Endpoints (JSON)
```
GET    /api/donor-types/          # List donor types
GET    /api/restaurants/          # List restaurants
GET    /api/ngos/                 # List NGOs
GET    /api/food/                 # List donations
POST   /api/food/                 # Create donation
```

### Gamification
```
GET    /api/badges/               # List all badges
GET    /api/profile/              # User profile with badges
GET    /api/leaderboard/          # Top donors
GET    /api/achievements/         # User achievements
GET    /api/stats/                # Detailed user stats
```

### Analytics
```
GET    /api/analytics/dashboard/     # Main dashboard
GET    /api/analytics/timeseries/    # Time-series data
GET    /api/analytics/heatmap/       # Geographic data
GET    /api/analytics/carbon/        # Carbon savings
POST   /api/analytics/export/        # Export reports
```

---

## 🗄️ Database Models

### Core Models
- **Restaurant** - Food donation sources
- **NGO** - Non-profit organizations
- **DonorType** - Donor categories
- **FoodDonation** - Donation records

### Gamification Models
- **Badge** - Achievement badges
- **UserProfile** - Extended user data
- **Achievement** - User achievements

### Analytics Models
- **DonationAnalytics** - Daily aggregated stats
- **GeographicActivity** - Location-based data
- **CarbonSavings** - Environmental impact
- **Report** - Generated reports

---

## 🎮 Gamification System

### Badges
- 🌱 **First Step** - 1 donation (10 pts)
- 🌿 **Getting Started** - 5 donations (25 pts)
- 🌳 **Generous Giver** - 10 donations (50 pts)
- 🦸 **Food Hero** - 25 donations (100 pts)
- ⭐ **Hunger Fighter** - 50 donations (200 pts)
- 🏆 **Community Champion** - 100 donations (500 pts)
- 💎 **Platinum Donor** - 250 donations (1000 pts)
- 👑 **Legend** - 500 donations (2500 pts)
- 🍽️ **Meal Saver** - 100 meals saved (150 pts)
- 🌍 **Eco Warrior** - 100kg CO₂ saved (200 pts)
- 🔥 **Week Streak** - 7 day streak (75 pts)
- 🥇 **Top Donor** - #1 on leaderboard (300 pts)

### Level System
- Level up every 100 points
- Track progress with visual progress bar
- Compete on leaderboards

---

## 📊 Analytics Features

### Dashboard Metrics
- Total donations
- Meals saved
- CO₂ emissions prevented
- Active donors/restaurants/NGOs
- Recent activities
- Top donors

### Environmental Impact
- CO₂ savings calculator (2.5kg per kg food)
- Equivalent metrics (trees planted, cars off road)
- Timeline tracking

### Reports
- Export as CSV or JSON
- Custom date ranges
- Daily/Weekly/Monthly reports
- For NGOs and government agencies

---

## 🔐 Admin Panel

Access: http://127.0.0.1:8000/admin/

**Default Credentials:**
- Username: `admin`
- Password: `admin123`

**Features:**
- Manage restaurants, NGOs, donor types
- View all donations
- Award badges to users
- View analytics
- Export data

---

## 🛠️ Management Commands

```bash
# Seed initial data (restaurants, NGOs, donations)
python manage.py seed_data

# Seed gamification data (badges, profiles)
python manage.py seed_gamification

# Create superuser
python manage.py createsuperuser

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic
```

---

## 📚 Documentation

Comprehensive documentation available in the project:

- **[ADMIN_FEATURES_GUIDE.md](backend/ADMIN_FEATURES_GUIDE.md)** - Admin panel guide
- **[API_TESTING_GUIDE.md](backend/API_TESTING_GUIDE.md)** - API documentation
- **[GAMIFICATION_ANALYTICS_GUIDE.md](backend/GAMIFICATION_ANALYTICS_GUIDE.md)** - Gamification & analytics
- **[USER_AUTHENTICATION_GUIDE.md](USER_AUTHENTICATION_GUIDE.md)** - Authentication system
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Quick reference card
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture

---

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Run with coverage
coverage run --source='.' manage.py test
coverage report
```

---

## 🚀 Deployment

### Production Checklist
- [ ] Set `DEBUG = False` in settings.py
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use environment variables for secrets
- [ ] Set up PostgreSQL database
- [ ] Configure static files serving
- [ ] Set up HTTPS
- [ ] Use gunicorn or similar WSGI server

### Example with Gunicorn
```bash
gunicorn serveplus.wsgi:application --bind 0.0.0.0:8000
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👥 Authors

- **Your Name** - Initial work

---

## 🙏 Acknowledgments

- Django and Django REST Framework communities
- All contributors and testers
- Food banks and NGOs fighting hunger

---

## 📞 Support

For issues or questions:
- Create an issue on GitHub
- Check the documentation
- Contact: your.email@example.com

---

## 🌟 Star this repo if you find it helpful!

---

**Made with ❤️ to fight food waste and hunger**
