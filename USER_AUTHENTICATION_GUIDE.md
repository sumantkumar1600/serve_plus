# ServePlus - User Authentication Guide

## 🔐 Authentication System Added!

Your ServePlus application now has a complete user authentication system!

---

## ✅ Features Implemented

### 1. **User Registration**
- Beautiful sign-up page
- Email and username validation
- Password confirmation
- Auto-login after registration
- Automatic profile creation

### 2. **User Login**
- Clean login interface
- Session-based authentication
- Error handling
- Remember user across pages

### 3. **User Logout**
- One-click logout
- Secure session termination
- Redirect to home

### 4. **User Profile**
- Personal dashboard
- View level and points
- See earned badges
- Track statistics
- Progress bar to next level

### 5. **Navigation**
- Login/Register buttons on home page
- User info displayed when logged in
- Profile link
- Logout button

---

## 🌐 Pages Available

### Authentication Pages

**Login Page:**
```
http://127.0.0.1:8000/login/
```
- Username and password fields
- Link to registration
- Back to home button

**Registration Page:**
```
http://127.0.0.1:8000/register/
```
- Username, email, password fields
- Password confirmation
- Validation (6+ characters, unique username/email)
- Link to login

**Profile Page:**
```
http://127.0.0.1:8000/profile/
```
- User avatar and name
- Level and points
- Progress bar
- Statistics (donations, meals saved, CO₂ saved, streak)
- Earned badges display

**Logout:**
```
http://127.0.0.1:8000/logout/
```
- Logs out and redirects to home

---

## 🎨 Design Features

All authentication pages feature:
- ✅ Beautiful gradient backgrounds
- ✅ Clean, modern design
- ✅ Responsive layout
- ✅ Smooth animations
- ✅ Error messages
- ✅ User-friendly forms
- ✅ Consistent branding

---

## 🚀 How to Use

### For New Users

1. **Go to Home Page**
   ```
   http://127.0.0.1:8000/
   ```

2. **Click "Sign Up"** (top right)

3. **Fill Registration Form:**
   - Username: Choose a unique username
   - Email: Your email address
   - Password: At least 6 characters
   - Confirm Password: Same as password

4. **Click "Sign Up"**
   - You'll be automatically logged in
   - Redirected to home page
   - Profile created automatically

5. **View Your Profile**
   - Click "My Profile" button
   - See your level, points, and badges

### For Existing Users

1. **Go to Home Page**
   ```
   http://127.0.0.1:8000/
   ```

2. **Click "Login"** (top right)

3. **Enter Credentials:**
   - Username: admin
   - Password: admin123

4. **Click "Login"**
   - You'll be logged in
   - See your name in top right
   - Access profile and logout buttons

### Logout

1. **Click "Logout"** button (top right when logged in)
2. You'll be logged out and redirected to home

---

## 👤 Test Accounts

### Admin Account (Already Created)
- **Username:** admin
- **Password:** admin123
- **Level:** 4
- **Points:** 350
- **Badges:** 3 earned

### Create Your Own Account
Just click "Sign Up" and create a new account!

---

## 🔒 Security Features

1. **Password Hashing**
   - Passwords are securely hashed
   - Never stored in plain text

2. **Session Management**
   - Secure session cookies
   - Auto-logout on browser close

3. **Validation**
   - Username uniqueness check
   - Email format validation
   - Password strength requirement (6+ chars)
   - Password confirmation match

4. **Protected Routes**
   - Profile page requires login
   - Redirects to login if not authenticated

---

## 📊 Profile Features

When you view your profile, you'll see:

### User Info
- Avatar (👤 icon)
- Username
- Level badge

### Progress Bar
- Current points in level
- Progress to next level
- Visual percentage bar

### Statistics Cards
- **Total Donations** - Number of donations made
- **Meals Saved** - Estimated meals saved
- **CO₂ Saved** - Environmental impact in kg
- **Day Streak** - Consecutive days with donations

### Badges Section
- All earned badges displayed
- Badge icon, name, and points
- Empty state if no badges yet

---

## 🎮 Gamification Integration

The authentication system is fully integrated with gamification:

1. **Auto Profile Creation**
   - UserProfile created on registration
   - Starts at Level 1 with 0 points

2. **Track Progress**
   - View your level and points
   - See progress to next level
   - Track donations and impact

3. **Earn Badges**
   - Make donations to earn badges
   - View earned badges in profile
   - Each badge awards points

4. **Compete**
   - Check leaderboard: `/api/leaderboard/`
   - See your rank
   - Compare with other users

---

## 🔗 Navigation Flow

```
Home Page
├── Not Logged In
│   ├── Login Button → Login Page
│   │   ├── Login Success → Home (logged in)
│   │   └── Sign Up Link → Register Page
│   └── Sign Up Button → Register Page
│       ├── Register Success → Home (logged in)
│       └── Login Link → Login Page
│
└── Logged In
    ├── Welcome Message (shows username)
    ├── My Profile Button → Profile Page
    │   └── View stats, badges, progress
    └── Logout Button → Logout → Home (logged out)
```

---

## 💻 API Integration

### Check Authentication Status
```javascript
// In your frontend
fetch('/api/profile/')
  .then(res => {
    if (res.status === 401) {
      // User not logged in
      window.location.href = '/login/';
    } else {
      // User logged in
      return res.json();
    }
  })
  .then(data => {
    console.log('User profile:', data);
  });
```

### Login via API (Optional)
```python
import requests

session = requests.Session()

# Get CSRF token
response = session.get('http://localhost:8000/login/')
csrftoken = session.cookies['csrftoken']

# Login
response = session.post(
    'http://localhost:8000/login/',
    data={
        'username': 'admin',
        'password': 'admin123',
        'csrfmiddlewaretoken': csrftoken
    },
    headers={'Referer': 'http://localhost:8000/login/'}
)

# Now you're logged in
profile = session.get('http://localhost:8000/api/profile/').json()
print(profile)
```

---

## 🎨 Customization

### Change Colors
Edit the CSS in `auth_views.py`:
```python
# Change gradient colors
background: linear-gradient(135deg, #YOUR_COLOR1 0%, #YOUR_COLOR2 100%);
```

### Add Fields
Add more fields to registration:
```python
# In register_page function
phone = request.POST.get('phone')
# Save to user profile
```

### Custom Validation
Add custom validation rules:
```python
if len(username) < 3:
    error_message = "Username must be at least 3 characters"
```

---

## 🐛 Troubleshooting

### Issue: Can't login
**Solution:** Check username and password are correct. Default admin credentials are admin/admin123.

### Issue: Registration fails
**Solution:** 
- Check username is unique
- Check email is unique
- Ensure password is 6+ characters
- Ensure passwords match

### Issue: Profile page shows error
**Solution:** Make sure you're logged in. Click "Login" first.

### Issue: Logout doesn't work
**Solution:** Clear browser cookies and try again.

---

## 📱 Mobile Responsive

All authentication pages are mobile-friendly:
- ✅ Responsive design
- ✅ Touch-friendly buttons
- ✅ Readable on small screens
- ✅ Proper viewport settings

---

## 🎉 Summary

**Authentication Features:**
- ✅ User registration with validation
- ✅ User login with session management
- ✅ User logout
- ✅ User profile page
- ✅ Navigation integration
- ✅ Gamification integration
- ✅ Beautiful UI design
- ✅ Mobile responsive
- ✅ Secure password handling
- ✅ Error handling

**All authentication is:**
- 🔐 Secure (password hashing, sessions)
- 🎨 Beautiful (modern design)
- 📱 Responsive (works on all devices)
- 🎮 Integrated (with gamification)
- 📊 Tracked (profiles, stats, badges)

**Your users can now:**
1. Create accounts
2. Login/logout
3. View their profiles
4. Track their progress
5. Earn badges and points
6. Compete on leaderboards

**Start using it now at http://127.0.0.1:8000/!** 🚀
