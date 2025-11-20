"""
Authentication views for user login, registration, and logout.
"""

from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from .models import UserProfile


@csrf_exempt
def login_page(request):
    """User login page - accepts any password for demo"""
    if request.user.is_authenticated:
        return redirect('/')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        
        # Try to get or create user (no password validation)
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            # Create user if doesn't exist
            user = User.objects.create_user(username=username, password='demo123')
        
        # Login without password check
        login(request, user, backend='django.contrib.auth.backends.ModelBackend')
        # Create profile if doesn't exist
        UserProfile.objects.get_or_create(user=user)
        return redirect('/')
    else:
        error_message = ""
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Login - ServePlus</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }}
            .login-container {{
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                width: 100%;
                max-width: 450px;
                padding: 40px;
            }}
            .logo {{
                text-align: center;
                margin-bottom: 30px;
            }}
            .logo h1 {{
                color: #667eea;
                font-size: 2.5em;
                margin-bottom: 10px;
            }}
            .logo p {{
                color: #6c757d;
                font-size: 1.1em;
            }}
            .form-group {{
                margin-bottom: 20px;
            }}
            .form-group label {{
                display: block;
                color: #495057;
                font-weight: 600;
                margin-bottom: 8px;
            }}
            .form-group input {{
                width: 100%;
                padding: 12px 15px;
                border: 2px solid #e9ecef;
                border-radius: 10px;
                font-size: 1em;
                transition: border-color 0.3s;
            }}
            .form-group input:focus {{
                outline: none;
                border-color: #667eea;
            }}
            .error-message {{
                background: #f8d7da;
                color: #721c24;
                padding: 12px;
                border-radius: 8px;
                margin-bottom: 20px;
                border: 1px solid #f5c6cb;
            }}
            .btn {{
                width: 100%;
                padding: 14px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 1.1em;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.3s, box-shadow 0.3s;
            }}
            .btn:hover {{
                transform: translateY(-2px);
                box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
            }}
            .links {{
                text-align: center;
                margin-top: 20px;
            }}
            .links a {{
                color: #667eea;
                text-decoration: none;
                font-weight: 600;
            }}
            .links a:hover {{
                text-decoration: underline;
            }}
            .divider {{
                text-align: center;
                margin: 20px 0;
                color: #6c757d;
            }}
            .back-home {{
                text-align: center;
                margin-top: 20px;
            }}
            .back-home a {{
                color: #6c757d;
                text-decoration: none;
            }}
            .back-home a:hover {{
                color: #667eea;
            }}
        </style>
    </head>
    <body>
        <div class="login-container">
            <div class="logo">
                <h1>🍽️ ServePlus</h1>
                <p>Welcome Back!</p>
            </div>
            
            {'<div class="error-message">❌ ' + error_message + '</div>' if error_message else ''}
            
            <form method="POST">
                <div class="form-group">
                    <label for="username">Username</label>
                    <input type="text" id="username" name="username" required autofocus 
                           placeholder="Enter any username">
                </div>
                
                <div class="form-group">
                    <label for="password">Password (optional)</label>
                    <input type="password" id="password" name="password" 
                           placeholder="Any password works for demo">
                    <div class="password-hint">Just enter any username to login!</div>
                </div>
                
                <button type="submit" class="btn">Login</button>
            </form>
            
            <div class="divider">or</div>
            
            <div class="links">
                <p>Don't have an account? <a href="/register/">Sign Up</a></p>
            </div>
            
            <div class="back-home">
                <a href="/">← Back to Home</a>
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)


@csrf_exempt
def register_page(request):
    """User registration page"""
    if request.user.is_authenticated:
        return redirect('/')
    
    error_message = ""
    success_message = ""
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email', f'{username}@demo.com')
        
        # Simple validation
        if User.objects.filter(username=username).exists():
            error_message = "Username already exists, try logging in instead"
        else:
            # Create user (password not required)
            user = User.objects.create_user(
                username=username,
                email=email,
                password='demo123'  # Default password
            )
            # Create profile
            UserProfile.objects.create(user=user)
            
            # Auto login
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            return redirect('/')
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Sign Up - ServePlus</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }}
            .register-container {{
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                width: 100%;
                max-width: 450px;
                padding: 40px;
            }}
            .logo {{
                text-align: center;
                margin-bottom: 30px;
            }}
            .logo h1 {{
                color: #667eea;
                font-size: 2.5em;
                margin-bottom: 10px;
            }}
            .logo p {{
                color: #6c757d;
                font-size: 1.1em;
            }}
            .form-group {{
                margin-bottom: 20px;
            }}
            .form-group label {{
                display: block;
                color: #495057;
                font-weight: 600;
                margin-bottom: 8px;
            }}
            .form-group input {{
                width: 100%;
                padding: 12px 15px;
                border: 2px solid #e9ecef;
                border-radius: 10px;
                font-size: 1em;
                transition: border-color 0.3s;
            }}
            .form-group input:focus {{
                outline: none;
                border-color: #667eea;
            }}
            .error-message {{
                background: #f8d7da;
                color: #721c24;
                padding: 12px;
                border-radius: 8px;
                margin-bottom: 20px;
                border: 1px solid #f5c6cb;
            }}
            .success-message {{
                background: #d4edda;
                color: #155724;
                padding: 12px;
                border-radius: 8px;
                margin-bottom: 20px;
                border: 1px solid #c3e6cb;
            }}
            .btn {{
                width: 100%;
                padding: 14px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 1.1em;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.3s, box-shadow 0.3s;
            }}
            .btn:hover {{
                transform: translateY(-2px);
                box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
            }}
            .links {{
                text-align: center;
                margin-top: 20px;
            }}
            .links a {{
                color: #667eea;
                text-decoration: none;
                font-weight: 600;
            }}
            .links a:hover {{
                text-decoration: underline;
            }}
            .divider {{
                text-align: center;
                margin: 20px 0;
                color: #6c757d;
            }}
            .back-home {{
                text-align: center;
                margin-top: 20px;
            }}
            .back-home a {{
                color: #6c757d;
                text-decoration: none;
            }}
            .back-home a:hover {{
                color: #667eea;
            }}
            .password-hint {{
                font-size: 0.85em;
                color: #6c757d;
                margin-top: 5px;
            }}
        </style>
    </head>
    <body>
        <div class="register-container">
            <div class="logo">
                <h1>🍽️ ServePlus</h1>
                <p>Join the Fight Against Food Waste!</p>
            </div>
            
            {'<div class="error-message">❌ ' + error_message + '</div>' if error_message else ''}
            {'<div class="success-message">✅ ' + success_message + '</div>' if success_message else ''}
            
            <form method="POST">
                <div class="form-group">
                    <label for="username">Username</label>
                    <input type="text" id="username" name="username" required autofocus
                           placeholder="Choose a username">
                </div>
                
                <div class="form-group">
                    <label for="email">Email (optional)</label>
                    <input type="email" id="email" name="email"
                           placeholder="your@email.com (optional)">
                    <div class="password-hint">Email is optional for demo</div>
                </div>
                
                <button type="submit" class="btn">Sign Up</button>
            </form>
            
            <div class="divider">or</div>
            
            <div class="links">
                <p>Already have an account? <a href="/login/">Login</a></p>
            </div>
            
            <div class="back-home">
                <a href="/">← Back to Home</a>
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)


def logout_view(request):
    """Logout user and redirect to home"""
    logout(request)
    return redirect('/')


def profile_page(request):
    """User profile page"""
    if not request.user.is_authenticated:
        return redirect('/login/')
    
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    badges = profile.badges.all()
    
    # Calculate progress to next level
    current_level_points = profile.level * 100
    next_level_points = (profile.level + 1) * 100
    points_in_level = profile.total_points - current_level_points
    progress_percentage = (points_in_level / 100) * 100
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>My Profile - ServePlus</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }}
            .container {{
                max-width: 1000px;
                margin: 0 auto;
                background: white;
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }}
            .header {{
                text-align: center;
                margin-bottom: 40px;
            }}
            .header h1 {{
                color: #667eea;
                font-size: 2.5em;
                margin-bottom: 10px;
            }}
            .back-btn {{
                display: inline-block;
                padding: 10px 20px;
                background: #667eea;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                margin-bottom: 20px;
            }}
            .back-btn:hover {{
                background: #5568d3;
            }}
            .profile-card {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                border-radius: 15px;
                margin-bottom: 30px;
            }}
            .profile-header {{
                display: flex;
                align-items: center;
                margin-bottom: 20px;
            }}
            .avatar {{
                width: 80px;
                height: 80px;
                background: white;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 2.5em;
                margin-right: 20px;
            }}
            .profile-info h2 {{
                font-size: 2em;
                margin-bottom: 5px;
            }}
            .level-badge {{
                display: inline-block;
                padding: 5px 15px;
                background: rgba(255,255,255,0.2);
                border-radius: 20px;
                font-size: 0.9em;
            }}
            .progress-bar {{
                background: rgba(255,255,255,0.2);
                border-radius: 10px;
                height: 30px;
                margin-top: 15px;
                overflow: hidden;
            }}
            .progress-fill {{
                background: white;
                height: 100%;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #667eea;
                font-weight: bold;
                transition: width 0.3s;
            }}
            .stats-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }}
            .stat-card {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 15px;
                text-align: center;
                border-left: 4px solid #667eea;
            }}
            .stat-card h3 {{
                font-size: 2em;
                color: #667eea;
                margin-bottom: 5px;
            }}
            .stat-card p {{
                color: #6c757d;
            }}
            .badges-section {{
                margin-top: 30px;
            }}
            .badges-section h3 {{
                color: #495057;
                margin-bottom: 20px;
                font-size: 1.5em;
            }}
            .badges-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
                gap: 15px;
            }}
            .badge-card {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 15px;
                text-align: center;
                transition: transform 0.3s;
            }}
            .badge-card:hover {{
                transform: scale(1.05);
            }}
            .badge-icon {{
                font-size: 3em;
                margin-bottom: 10px;
            }}
            .badge-name {{
                font-weight: bold;
                color: #495057;
                margin-bottom: 5px;
            }}
            .badge-points {{
                color: #667eea;
                font-size: 0.9em;
            }}
            .no-badges {{
                text-align: center;
                padding: 40px;
                color: #6c757d;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/" class="back-btn">← Back to Home</a>
            
            <div class="header">
                <h1>👤 My Profile</h1>
            </div>
            
            <div class="profile-card">
                <div class="profile-header">
                    <div class="avatar">👤</div>
                    <div class="profile-info">
                        <h2>{request.user.username}</h2>
                        <span class="level-badge">⭐ Level {profile.level}</span>
                    </div>
                </div>
                <div>
                    <strong>{profile.total_points} Points</strong>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {progress_percentage}%">
                            {points_in_level}/100 to Level {profile.level + 1}
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="stats-grid">
                <div class="stat-card">
                    <h3>{profile.total_donations}</h3>
                    <p>Total Donations</p>
                </div>
                <div class="stat-card">
                    <h3>{profile.total_meals_saved}</h3>
                    <p>Meals Saved</p>
                </div>
                <div class="stat-card">
                    <h3>{float(profile.total_co2_saved):.1f} kg</h3>
                    <p>CO₂ Saved</p>
                </div>
                <div class="stat-card">
                    <h3>{profile.streak_days}</h3>
                    <p>Day Streak</p>
                </div>
            </div>
            
            <div class="badges-section">
                <h3>🏆 Badges Earned ({badges.count()})</h3>
                {'<div class="badges-grid">' if badges.exists() else '<div class="no-badges">No badges earned yet. Start donating to earn badges!</div>'}
    """
    
    for badge in badges:
        html += f"""
                    <div class="badge-card">
                        <div class="badge-icon">{badge.icon}</div>
                        <div class="badge-name">{badge.name}</div>
                        <div class="badge-points">+{badge.points} pts</div>
                    </div>
        """
    
    if badges.exists():
        html += "</div>"
    
    html += """
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)
