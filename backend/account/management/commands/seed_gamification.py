"""
Management command to seed gamification data (badges, profiles, etc.)
Usage: python manage.py seed_gamification
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from account.models import Badge, UserProfile, Achievement, CarbonSavings, FoodDonation
from decimal import Decimal
from datetime import datetime, timedelta
import random


class Command(BaseCommand):
    help = 'Seeds gamification data (badges, profiles, carbon savings)'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Starting gamification data seeding...'))

        # Create Badges
        badges_data = [
            {
                'name': 'First Step',
                'description': 'Made your first donation',
                'badge_type': 'bronze',
                'icon': '🌱',
                'requirement': 1,
                'points': 10
            },
            {
                'name': 'Getting Started',
                'description': 'Made 5 donations',
                'badge_type': 'bronze',
                'icon': '🌿',
                'requirement': 5,
                'points': 25
            },
            {
                'name': 'Generous Giver',
                'description': 'Made 10 donations',
                'badge_type': 'silver',
                'icon': '🌳',
                'requirement': 10,
                'points': 50
            },
            {
                'name': 'Food Hero',
                'description': 'Made 25 donations',
                'badge_type': 'silver',
                'icon': '🦸',
                'requirement': 25,
                'points': 100
            },
            {
                'name': 'Hunger Fighter',
                'description': 'Made 50 donations',
                'badge_type': 'gold',
                'icon': '⭐',
                'requirement': 50,
                'points': 200
            },
            {
                'name': 'Community Champion',
                'description': 'Made 100 donations',
                'badge_type': 'gold',
                'icon': '🏆',
                'requirement': 100,
                'points': 500
            },
            {
                'name': 'Platinum Donor',
                'description': 'Made 250 donations',
                'badge_type': 'platinum',
                'icon': '💎',
                'requirement': 250,
                'points': 1000
            },
            {
                'name': 'Legend',
                'description': 'Made 500 donations',
                'badge_type': 'platinum',
                'icon': '👑',
                'requirement': 500,
                'points': 2500
            },
            {
                'name': 'Meal Saver',
                'description': 'Saved 100 meals from waste',
                'badge_type': 'special',
                'icon': '🍽️',
                'requirement': 100,
                'points': 150
            },
            {
                'name': 'Eco Warrior',
                'description': 'Saved 100kg of CO₂',
                'badge_type': 'special',
                'icon': '🌍',
                'requirement': 20,
                'points': 200
            },
            {
                'name': 'Week Streak',
                'description': 'Donated for 7 consecutive days',
                'badge_type': 'special',
                'icon': '🔥',
                'requirement': 7,
                'points': 75
            },
            {
                'name': 'Top Donor',
                'description': 'Ranked #1 on leaderboard',
                'badge_type': 'special',
                'icon': '🥇',
                'requirement': 1,
                'points': 300
            },
        ]

        for badge_data in badges_data:
            badge, created = Badge.objects.get_or_create(
                name=badge_data['name'],
                defaults=badge_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created badge: {badge.icon} {badge.name}'))

        # Create user profiles for existing users
        users = User.objects.all()
        for user in users:
            profile, created = UserProfile.objects.get_or_create(user=user)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created profile for: {user.username}'))

        # Calculate carbon savings for existing donations
        donations = FoodDonation.objects.filter(is_active=True)
        for donation in donations:
            if not hasattr(donation, 'carbon_savings'):
                # Estimate weight based on quantity (rough estimate)
                estimated_weight = Decimal(random.uniform(5, 50))
                
                carbon_savings = CarbonSavings.objects.create(
                    donation=donation,
                    estimated_weight_kg=estimated_weight
                )
                carbon_savings.calculate_co2_savings()
                self.stdout.write(self.style.SUCCESS(
                    f'✓ Calculated carbon savings for donation #{donation.id}: {carbon_savings.co2_saved_kg} kg CO₂'
                ))

        # Update admin user profile with sample data
        try:
            admin_user = User.objects.get(username='admin')
            admin_profile = UserProfile.objects.get(user=admin_user)
            
            # Count admin's donations
            admin_donations = FoodDonation.objects.filter(
                is_active=True
            ).count()
            
            admin_profile.total_donations = admin_donations
            admin_profile.total_meals_saved = admin_donations * 50  # Estimate
            admin_profile.total_points = admin_donations * 10
            admin_profile.level = (admin_profile.total_points // 100) + 1
            
            # Calculate total CO2 saved
            total_co2 = CarbonSavings.objects.aggregate(
                total=Sum('co2_saved_kg')
            )['total'] or 0
            admin_profile.total_co2_saved = total_co2
            
            admin_profile.save()
            
            # Award badges
            admin_profile.check_and_award_badges()
            
            self.stdout.write(self.style.SUCCESS(
                f'✓ Updated admin profile: Level {admin_profile.level}, {admin_profile.total_points} points'
            ))
            
            # Create sample achievements
            if admin_profile.total_donations >= 1:
                Achievement.objects.get_or_create(
                    user=admin_user,
                    title='Welcome to ServePlus!',
                    defaults={
                        'description': 'You made your first donation and joined the fight against food waste!',
                        'points_earned': 10
                    }
                )
                self.stdout.write(self.style.SUCCESS('✓ Created welcome achievement'))
            
        except User.DoesNotExist:
            self.stdout.write(self.style.WARNING('⚠ Admin user not found'))

        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('Gamification data seeding completed!'))
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(self.style.SUCCESS('\nNew Features Available:'))
        self.stdout.write(self.style.SUCCESS('  🏆 Badges - 12 badges created'))
        self.stdout.write(self.style.SUCCESS('  👤 User Profiles - Profiles created for all users'))
        self.stdout.write(self.style.SUCCESS('  🌍 Carbon Savings - CO₂ calculations added'))
        self.stdout.write(self.style.SUCCESS('  🎯 Achievements - Sample achievements created'))
        self.stdout.write(self.style.SUCCESS('\nAPI Endpoints:'))
        self.stdout.write(self.style.SUCCESS('  /api/badges/ - View all badges'))
        self.stdout.write(self.style.SUCCESS('  /api/profile/ - Your profile'))
        self.stdout.write(self.style.SUCCESS('  /api/leaderboard/ - Top donors'))
        self.stdout.write(self.style.SUCCESS('  /api/analytics/dashboard/ - Analytics dashboard'))
        self.stdout.write(self.style.SUCCESS('  /api/analytics/carbon/ - Carbon savings'))


# Import Sum for aggregation
from django.db.models import Sum
