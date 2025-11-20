# ServePlus - Gamification & Analytics Guide

## 🎮 New Features Added

This guide covers the advanced gamification and analytics features added to ServePlus.

---

## 🏆 Gamification Features

### 1. Badges System

**12 Badges Available:**
- 🌱 **First Step** - Made your first donation (1 donation, 10 pts)
- 🌿 **Getting Started** - Made 5 donations (5 donations, 25 pts)
- 🌳 **Generous Giver** - Made 10 donations (10 donations, 50 pts)
- 🦸 **Food Hero** - Made 25 donations (25 donations, 100 pts)
- ⭐ **Hunger Fighter** - Made 50 donations (50 donations, 200 pts)
- 🏆 **Community Champion** - Made 100 donations (100 donations, 500 pts)
- 💎 **Platinum Donor** - Made 250 donations (250 donations, 1000 pts)
- 👑 **Legend** - Made 500 donations (500 donations, 2500 pts)
- 🍽️ **Meal Saver** - Saved 100 meals from waste (100 meals, 150 pts)
- 🌍 **Eco Warrior** - Saved 100kg of CO₂ (20 donations, 200 pts)
- 🔥 **Week Streak** - Donated for 7 consecutive days (7 days, 75 pts)
- 🥇 **Top Donor** - Ranked #1 on leaderboard (rank 1, 300 pts)

**API Endpoints:**
```
GET /api/badges/                    # List all badges
GET /api/profile/                   # Your profile with badges
POST /api/award-badge/              # Award badge (admin only)
```

### 2. User Profiles

Each user has a profile tracking:
- **Total Points** - Earned through donations and badges
- **Level** - Increases every 100 points
- **Total Donations** - Number of donations made
- **Total Meals Saved** - Estimated meals saved
- **Total CO₂ Saved** - Environmental impact in kg
- **Badges Earned** - Collection of earned badges
- **Streak Days** - Consecutive days with donations

**API Endpoints:**
```
GET /api/profile/                   # Get your profile
GET /api/stats/                     # Detailed user statistics
```

### 3. Leaderboard

Compete with other donors!

**Features:**
- Rank by total points
- Filter by period (all-time, month, week)
- Show top 10 (or custom limit)
- Display: rank, username, points, donations, meals saved, level, badges

**API Endpoints:**
```
GET /api/leaderboard/               # All-time leaderboard
GET /api/leaderboard/?period=month  # Monthly leaderboard
GET /api/leaderboard/?period=week   # Weekly leaderboard
GET /api/leaderboard/?limit=20      # Top 20 donors
```

**Example Response:**
```json
[
  {
    "rank": 1,
    "username": "admin",
    "total_points": 350,
    "total_donations": 4,
    "total_meals_saved": 200,
    "level": 4,
    "badges_count": 3
  }
]
```

### 4. Achievements

Track milestones and accomplishments!

**API Endpoints:**
```
GET /api/achievements/              # Your achievements
```

**Example Response:**
```json
[
  {
    "id": 1,
    "username": "admin",
    "badge_name": "First Step",
    "title": "Welcome to ServePlus!",
    "description": "You made your first donation...",
    "points_earned": 10,
    "achieved_at": "2025-11-20T04:45:00Z"
  }
]
```

---

## 📊 Advanced Analytics

### 1. Analytics Dashboard

Comprehensive overview of all activities.

**API Endpoint:**
```
GET /api/analytics/dashboard/
```

**Response Includes:**
- Total donations
- Total meals saved
- Total CO₂ saved
- Active donors, restaurants, NGOs
- Donations this month/week
- Top 5 donors
- Recent 10 activities
- Geographic distribution

**Example Response:**
```json
{
  "total_donations": 4,
  "total_meals_saved": 200,
  "total_co2_saved": 152.04,
  "active_donors": 2,
  "active_restaurants": 3,
  "active_ngos": 3,
  "donations_this_month": 4,
  "donations_this_week": 4,
  "top_donors": [...],
  "recent_activities": [...],
  "geographic_distribution": [...]
}
```

### 2. Time-Series Analytics

Track donations over time for graphs.

**API Endpoint:**
```
GET /api/analytics/timeseries/?period=day    # Last 30 days
GET /api/analytics/timeseries/?period=week   # Last 12 weeks
GET /api/analytics/timeseries/?period=month  # Last 12 months
```

**Example Response:**
```json
[
  {
    "date": "2025-11-20",
    "count": 4
  },
  {
    "date": "2025-11-19",
    "count": 2
  }
]
```

**Use Case:** Create line charts showing donation trends.

### 3. Geographic Heatmap

Visualize donation activity on a map.

**API Endpoint:**
```
GET /api/analytics/heatmap/
```

**Response Includes:**
- Geographic activities (lat/lng, donation count)
- Restaurant locations with donation counts
- NGO locations with donation counts

**Example Response:**
```json
{
  "activities": [
    {
      "location_name": "Downtown",
      "latitude": "40.712800",
      "longitude": "-74.006000",
      "donation_count": 10,
      "total_meals": 500
    }
  ],
  "restaurants": [...],
  "ngos": [...]
}
```

**Use Case:** Create heatmap visualization showing hotspots of donation activity.

### 4. Carbon Savings Tracker

Track environmental impact!

**Formula:** 2.5 kg CO₂ saved per kg of food waste prevented

**API Endpoints:**
```
GET /api/analytics/carbon/          # Total carbon savings
POST /api/analytics/carbon/         # Calculate for donation
```

**GET Response:**
```json
{
  "total_co2_saved_kg": 152.04,
  "total_weight_kg": 60.82,
  "trees_equivalent": 7.24,
  "cars_off_road_days": 12.08,
  "timeline": [
    {
      "date": "2025-11-20",
      "daily_co2": 152.04
    }
  ]
}
```

**Fun Equivalents:**
- **Trees Planted:** 1 tree absorbs ~21kg CO₂/year
- **Cars Off Road:** Average car emits 4.6 tons CO₂/year

**POST Request:**
```json
{
  "donation_id": 1,
  "estimated_weight_kg": 25.5
}
```

### 5. Donor Demographics

Analyze donor patterns and categories.

**API Endpoint:**
```
GET /api/analytics/demographics/
```

**Response Includes:**
- Demographics by category
- Category breakdown (restaurants, NGOs, individuals, etc.)
- Total donations and meals per category

### 6. Export Reports

Generate downloadable reports!

**API Endpoint:**
```
POST /api/analytics/export/
```

**Request Body:**
```json
{
  "report_type": "monthly",
  "export_format": "csv",
  "start_date": "2025-11-01",
  "end_date": "2025-11-30"
}
```

**Export Formats:**
- **CSV** - Spreadsheet format
- **JSON** - Structured data
- **PDF** - Coming soon

**Report Types:**
- Daily
- Weekly
- Monthly
- Custom date range

**Use Case:** NGOs and government agencies can download reports for compliance and analysis.

**View Reports:**
```
GET /api/analytics/reports/         # List all generated reports
```

---

## 🎯 Use Cases

### For Donors

1. **Track Progress**
   - View your profile: `/api/profile/`
   - See your achievements: `/api/achievements/`
   - Check your stats: `/api/stats/`

2. **Compete**
   - Check leaderboard: `/api/leaderboard/`
   - See your rank
   - Earn badges

3. **Environmental Impact**
   - View CO₂ saved: `/api/analytics/carbon/`
   - See equivalent metrics (trees, cars)

### For Administrators

1. **Monitor Activity**
   - Dashboard: `/api/analytics/dashboard/`
   - Time-series: `/api/analytics/timeseries/`
   - Heatmap: `/api/analytics/heatmap/`

2. **Generate Reports**
   - Export data: `/api/analytics/export/`
   - Download CSV/JSON
   - Share with stakeholders

3. **Manage Gamification**
   - Award badges: `/api/award-badge/`
   - View demographics: `/api/analytics/demographics/`

### For NGOs

1. **Track Impact**
   - Total meals saved
   - CO₂ emissions prevented
   - Geographic reach

2. **Report to Stakeholders**
   - Export monthly reports
   - Show environmental impact
   - Demonstrate community engagement

---

## 📱 Frontend Integration Examples

### Display User Profile

```javascript
fetch('/api/profile/', {
  headers: {
    'Authorization': 'Token YOUR_TOKEN'
  }
})
.then(res => res.json())
.then(data => {
  console.log(`Level ${data.level}`);
  console.log(`${data.total_points} points`);
  console.log(`${data.badges.length} badges earned`);
});
```

### Show Leaderboard

```javascript
fetch('/api/leaderboard/?limit=10')
.then(res => res.json())
.then(leaderboard => {
  leaderboard.forEach(user => {
    console.log(`#${user.rank} ${user.username} - ${user.total_points} pts`);
  });
});
```

### Display Carbon Savings

```javascript
fetch('/api/analytics/carbon/')
.then(res => res.json())
.then(data => {
  console.log(`${data.total_co2_saved_kg} kg CO₂ saved`);
  console.log(`Equivalent to ${data.trees_equivalent} trees planted`);
});
```

### Create Time-Series Chart

```javascript
fetch('/api/analytics/timeseries/?period=month')
.then(res => res.json())
.then(data => {
  // Use with Chart.js, D3.js, or any charting library
  const labels = data.map(d => d.month);
  const values = data.map(d => d.count);
  // Create chart...
});
```

### Generate Heatmap

```javascript
fetch('/api/analytics/heatmap/')
.then(res => res.json())
.then(data => {
  // Use with Google Maps, Leaflet, or Mapbox
  data.activities.forEach(activity => {
    // Add marker at activity.latitude, activity.longitude
    // Size/color based on activity.donation_count
  });
});
```

---

## 🎨 UI/UX Recommendations

### Gamification Elements

1. **Progress Bars**
   - Show progress to next level
   - Display badge requirements

2. **Notifications**
   - "You earned a badge!"
   - "Level up!"
   - "New achievement unlocked!"

3. **Visual Badges**
   - Display earned badges prominently
   - Show locked badges (grayed out)
   - Animate badge earning

4. **Leaderboard Design**
   - Highlight current user
   - Show top 3 with special styling
   - Display user's rank even if not in top 10

### Analytics Visualizations

1. **Dashboard Cards**
   - Total donations (big number)
   - CO₂ saved (with tree icon)
   - Meals saved (with plate icon)
   - Active donors (with people icon)

2. **Charts**
   - Line chart for time-series
   - Pie chart for donor categories
   - Bar chart for top donors

3. **Heatmap**
   - Interactive map
   - Color intensity based on activity
   - Clickable markers with details

4. **Impact Metrics**
   - "You saved X meals!"
   - "That's like planting X trees!"
   - "X cars off the road for a day!"

---

## 🔧 Admin Panel

All new models are available in Django Admin:

**Gamification:**
- `/admin/account/badge/` - Manage badges
- `/admin/account/userprofile/` - View user profiles
- `/admin/account/achievement/` - View achievements

**Analytics:**
- `/admin/account/donationanalytics/` - Daily analytics
- `/admin/account/geographicactivity/` - Geographic data
- `/admin/account/carbonsavings/` - Carbon calculations
- `/admin/account/donordemographics/` - Demographics
- `/admin/account/report/` - Generated reports

---

## 🚀 Quick Start

### 1. Seed Gamification Data
```bash
python manage.py seed_gamification
```

This creates:
- 12 badges
- User profiles for all users
- Carbon savings calculations
- Sample achievements

### 2. Test Endpoints

```bash
# Get your profile
curl http://localhost:8000/api/profile/ \
  -H "Authorization: Token YOUR_TOKEN"

# View leaderboard
curl http://localhost:8000/api/leaderboard/

# Analytics dashboard
curl http://localhost:8000/api/analytics/dashboard/

# Carbon savings
curl http://localhost:8000/api/analytics/carbon/
```

### 3. Integrate with Frontend

Use the API endpoints to:
- Display user profile and badges
- Show leaderboard
- Visualize analytics
- Track environmental impact

---

## 📈 Future Enhancements

Potential additions:
- **Social Features:** Share achievements on social media
- **Challenges:** Weekly/monthly donation challenges
- **Teams:** Create teams and compete
- **Rewards:** Redeem points for real rewards
- **Push Notifications:** Real-time achievement notifications
- **Mobile App:** Native iOS/Android apps
- **AI Predictions:** Predict donation patterns
- **Blockchain:** NFT badges for major achievements

---

## 🎉 Summary

**Gamification Features:**
- ✅ 12 badges with points system
- ✅ User profiles with levels
- ✅ Leaderboard (all-time, monthly, weekly)
- ✅ Achievements tracking
- ✅ Streak tracking

**Analytics Features:**
- ✅ Comprehensive dashboard
- ✅ Time-series data for graphs
- ✅ Geographic heatmap data
- ✅ Carbon savings calculator
- ✅ Donor demographics
- ✅ Export reports (CSV/JSON)

**All features are:**
- 🔐 Properly secured with permissions
- 📱 API-ready for frontend integration
- 🎨 Admin panel integrated
- 📊 Database optimized with indexes
- 📚 Fully documented

**Start engaging your users and tracking impact today!** 🚀
