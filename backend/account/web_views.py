"""
Web views for displaying data in HTML format (user-friendly pages).
"""

from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from .models import Restaurant, NGO, FoodDonation, DonorType, UserProfile, Badge, CarbonSavings
from django.db.models import Sum, Count


def restaurants_page(request):
    """Display restaurants in a nice HTML page"""
    restaurants = Restaurant.objects.filter(is_active=True)
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Restaurants - ServePlus</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }}
            .container {{
                max-width: 1200px;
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
            .stats {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }}
            .stat-card {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 15px;
                text-align: center;
            }}
            .stat-card h3 {{
                font-size: 2em;
                margin-bottom: 5px;
            }}
            .restaurant-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
                gap: 20px;
            }}
            .restaurant-card {{
                background: #f8f9fa;
                border-radius: 15px;
                padding: 25px;
                border-left: 5px solid #667eea;
                transition: transform 0.3s, box-shadow 0.3s;
            }}
            .restaurant-card:hover {{
                transform: translateY(-5px);
                box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
            }}
            .restaurant-card h3 {{
                color: #667eea;
                font-size: 1.5em;
                margin-bottom: 15px;
            }}
            .info-row {{
                display: flex;
                align-items: center;
                margin: 10px 0;
                color: #495057;
            }}
            .info-row .icon {{
                margin-right: 10px;
                font-size: 1.2em;
            }}
            .map-link {{
                display: inline-block;
                margin-top: 10px;
                padding: 8px 15px;
                background: #28a745;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                font-size: 0.9em;
            }}
            .map-link:hover {{
                background: #218838;
            }}
            .badge {{
                display: inline-block;
                padding: 5px 10px;
                background: #28a745;
                color: white;
                border-radius: 5px;
                font-size: 0.85em;
                margin-top: 10px;
            }}
            .badge.inactive {{
                background: #dc3545;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/" class="back-btn">← Back to Home</a>
            
            <div class="header">
                <h1>🏪 Registered Restaurants</h1>
                <p>Food donation partners making a difference</p>
            </div>
            
            <div class="stats">
                <div class="stat-card">
                    <h3>{restaurants.count()}</h3>
                    <p>Total Restaurants</p>
                </div>
                <div class="stat-card">
                    <h3>{sum(r.donations.count() for r in restaurants)}</h3>
                    <p>Total Donations</p>
                </div>
            </div>
            
            <div class="restaurant-grid">
    """
    
    for restaurant in restaurants:
        donation_count = restaurant.donations.filter(is_active=True).count()
        status_badge = '<span class="badge">Active</span>' if restaurant.is_active else '<span class="badge inactive">Inactive</span>'
        
        html += f"""
                <div class="restaurant-card">
                    <h3>{restaurant.name}</h3>
                    <div class="info-row">
                        <span class="icon">📍</span>
                        <span>{restaurant.address}</span>
                    </div>
                    <div class="info-row">
                        <span class="icon">📞</span>
                        <span>{restaurant.contact_number}</span>
                    </div>
                    {f'<div class="info-row"><span class="icon">🆔</span><span>{restaurant.registration_id}</span></div>' if restaurant.registration_id else ''}
                    <div class="info-row">
                        <span class="icon">🍽️</span>
                        <span>{donation_count} donations made</span>
                    </div>
                    <div class="info-row">
                        <span class="icon">👤</span>
                        <span>Added by: {restaurant.added_by.username if restaurant.added_by else 'N/A'}</span>
                    </div>
                    {status_badge}
                    <a href="https://www.google.com/maps?q={restaurant.latitude},{restaurant.longitude}" 
                       target="_blank" class="map-link">📍 View on Map</a>
                </div>
        """
    
    html += """
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)


def ngos_page(request):
    """Display NGOs in a nice HTML page"""
    ngos = NGO.objects.filter(is_active=True)
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>NGOs - ServePlus</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }}
            .container {{
                max-width: 1200px;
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
            .stats {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }}
            .stat-card {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 15px;
                text-align: center;
            }}
            .stat-card h3 {{
                font-size: 2em;
                margin-bottom: 5px;
            }}
            .ngo-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
                gap: 20px;
            }}
            .ngo-card {{
                background: #f8f9fa;
                border-radius: 15px;
                padding: 25px;
                border-left: 5px solid #28a745;
                transition: transform 0.3s, box-shadow 0.3s;
            }}
            .ngo-card:hover {{
                transform: translateY(-5px);
                box-shadow: 0 10px 30px rgba(40, 167, 69, 0.3);
            }}
            .ngo-card h3 {{
                color: #28a745;
                font-size: 1.5em;
                margin-bottom: 10px;
            }}
            .description {{
                color: #6c757d;
                font-style: italic;
                margin-bottom: 15px;
                line-height: 1.5;
            }}
            .info-row {{
                display: flex;
                align-items: center;
                margin: 10px 0;
                color: #495057;
            }}
            .info-row .icon {{
                margin-right: 10px;
                font-size: 1.2em;
            }}
            .map-link {{
                display: inline-block;
                margin-top: 10px;
                padding: 8px 15px;
                background: #28a745;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                font-size: 0.9em;
            }}
            .map-link:hover {{
                background: #218838;
            }}
            .badge {{
                display: inline-block;
                padding: 5px 10px;
                background: #28a745;
                color: white;
                border-radius: 5px;
                font-size: 0.85em;
                margin-top: 10px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/" class="back-btn">← Back to Home</a>
            
            <div class="header">
                <h1>🤝 Registered NGOs</h1>
                <p>Organizations fighting hunger in our community</p>
            </div>
            
            <div class="stats">
                <div class="stat-card">
                    <h3>{ngos.count()}</h3>
                    <p>Total NGOs</p>
                </div>
                <div class="stat-card">
                    <h3>{sum(n.donations.count() for n in ngos)}</h3>
                    <p>Total Donations</p>
                </div>
            </div>
            
            <div class="ngo-grid">
    """
    
    for ngo in ngos:
        donation_count = ngo.donations.filter(is_active=True).count()
        
        html += f"""
                <div class="ngo-card">
                    <h3>{ngo.name}</h3>
                    <p class="description">{ngo.description}</p>
                    <div class="info-row">
                        <span class="icon">📍</span>
                        <span>{ngo.address}</span>
                    </div>
                    <div class="info-row">
                        <span class="icon">📞</span>
                        <span>{ngo.contact_number}</span>
                    </div>
                    <div class="info-row">
                        <span class="icon">📜</span>
                        <span>License: {ngo.license_registration_number}</span>
                    </div>
                    <div class="info-row">
                        <span class="icon">🍽️</span>
                        <span>{donation_count} donations received</span>
                    </div>
                    <div class="info-row">
                        <span class="icon">👤</span>
                        <span>Added by: {ngo.added_by.username if ngo.added_by else 'N/A'}</span>
                    </div>
                    <span class="badge">Active</span>
                    <a href="https://www.google.com/maps?q={ngo.latitude},{ngo.longitude}" 
                       target="_blank" class="map-link">📍 View on Map</a>
                </div>
        """
    
    html += """
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)


def donations_page(request):
    """Display food donations in a nice HTML page"""
    donations = FoodDonation.objects.filter(is_active=True).order_by('-created_at')
    
    # Calculate stats
    total_donations = donations.count()
    restaurant_donations = donations.filter(restaurant__isnull=False).count()
    ngo_donations = donations.filter(ngo__isnull=False).count()
    individual_donations = donations.filter(restaurant__isnull=True, ngo__isnull=True).count()
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Food Donations - ServePlus</title>
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }}
            .container {{
                max-width: 1200px;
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
            .stats {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
                gap: 15px;
                margin-bottom: 30px;
            }}
            .stat-card {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 15px;
                text-align: center;
            }}
            .stat-card h3 {{
                font-size: 2em;
                margin-bottom: 5px;
            }}
            .stat-card p {{
                font-size: 0.9em;
            }}
            .donation-list {{
                display: grid;
                gap: 20px;
            }}
            .donation-card {{
                background: #f8f9fa;
                border-radius: 15px;
                padding: 25px;
                border-left: 5px solid #ffc107;
                transition: transform 0.3s, box-shadow 0.3s;
            }}
            .donation-card:hover {{
                transform: translateX(5px);
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            }}
            .donation-header {{
                display: flex;
                justify-content: space-between;
                align-items: start;
                margin-bottom: 15px;
            }}
            .donation-header h3 {{
                color: #667eea;
                font-size: 1.4em;
            }}
            .source-badge {{
                padding: 5px 12px;
                border-radius: 20px;
                font-size: 0.85em;
                font-weight: bold;
            }}
            .source-restaurant {{
                background: #667eea;
                color: white;
            }}
            .source-ngo {{
                background: #28a745;
                color: white;
            }}
            .source-individual {{
                background: #ffc107;
                color: #333;
            }}
            .donation-details {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 15px;
                margin-top: 15px;
            }}
            .detail-item {{
                display: flex;
                align-items: center;
                color: #495057;
            }}
            .detail-item .icon {{
                margin-right: 10px;
                font-size: 1.2em;
            }}
            .description {{
                margin-top: 15px;
                padding: 15px;
                background: white;
                border-radius: 8px;
                color: #6c757d;
                font-style: italic;
            }}
            .timestamp {{
                text-align: right;
                color: #6c757d;
                font-size: 0.85em;
                margin-top: 10px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/" class="back-btn">← Back to Home</a>
            
            <div class="header">
                <h1>🍽️ Food Donations</h1>
                <p>Making a difference, one meal at a time</p>
            </div>
            
            <div class="stats">
                <div class="stat-card">
                    <h3>{total_donations}</h3>
                    <p>Total Donations</p>
                </div>
                <div class="stat-card">
                    <h3>{restaurant_donations}</h3>
                    <p>From Restaurants</p>
                </div>
                <div class="stat-card">
                    <h3>{ngo_donations}</h3>
                    <p>From NGOs</p>
                </div>
                <div class="stat-card">
                    <h3>{individual_donations}</h3>
                    <p>From Individuals</p>
                </div>
            </div>
            
            <div class="donation-list">
    """
    
    for donation in donations:
        # Determine source
        if donation.restaurant:
            source = f'<span class="source-badge source-restaurant">🏪 {donation.restaurant.name}</span>'
        elif donation.ngo:
            source = f'<span class="source-badge source-ngo">🤝 {donation.ngo.name}</span>'
        else:
            source = f'<span class="source-badge source-individual">👤 {donation.donor_name}</span>'
        
        description_html = f'<div class="description">"{donation.description}"</div>' if donation.description else ''
        
        html += f"""
                <div class="donation-card">
                    <div class="donation-header">
                        <h3>{donation.food_type}</h3>
                        {source}
                    </div>
                    <div class="donation-details">
                        <div class="detail-item">
                            <span class="icon">📦</span>
                            <span><strong>Quantity:</strong> {donation.quantity}</span>
                        </div>
                        <div class="detail-item">
                            <span class="icon">📍</span>
                            <span><strong>Location:</strong> {donation.location}</span>
                        </div>
                        <div class="detail-item">
                            <span class="icon">🕐</span>
                            <span><strong>Pickup:</strong> {donation.pickup_time}</span>
                        </div>
                        <div class="detail-item">
                            <span class="icon">📞</span>
                            <span><strong>Contact:</strong> {donation.contact_number}</span>
                        </div>
                    </div>
                    {description_html}
                    <div class="timestamp">
                        Posted on {donation.created_at.strftime('%B %d, %Y at %I:%M %p')}
                    </div>
                </div>
        """
    
    html += """
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)
