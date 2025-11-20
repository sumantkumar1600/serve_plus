"""
Management command to seed initial data for ServePlus application.
Usage: python manage.py seed_data
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from account.models import DonorType, Restaurant, NGO, FoodDonation


class Command(BaseCommand):
    help = 'Seeds the database with initial data for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Starting data seeding...'))

        # Create admin user if not exists
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@serveplus.com',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('✓ Created admin user (username: admin, password: admin123)'))
        else:
            self.stdout.write(self.style.WARNING('⚠ Admin user already exists'))

        # Create Donor Types
        donor_types_data = [
            'Restaurant',
            'NGO',
            'Individual',
            'Organization',
            'Corporate',
            'Community Group'
        ]
        
        donor_types = {}
        for dt_name in donor_types_data:
            dt, created = DonorType.objects.get_or_create(
                donor_type=dt_name,
                defaults={'is_active': True}
            )
            donor_types[dt_name] = dt
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created donor type: {dt_name}'))

        # Create Restaurants
        restaurants_data = [
            {
                'name': 'Golden Palace Restaurant',
                'address': '123 Main Street, Downtown',
                'contact_number': '555-0101',
                'registration_id': 'REST-001',
                'latitude': 40.7128,
                'longitude': -74.0060,
            },
            {
                'name': 'Spice Garden',
                'address': '456 Oak Avenue, Midtown',
                'contact_number': '555-0102',
                'registration_id': 'REST-002',
                'latitude': 40.7589,
                'longitude': -73.9851,
            },
            {
                'name': 'The Green Leaf Cafe',
                'address': '789 Pine Road, Uptown',
                'contact_number': '555-0103',
                'registration_id': 'REST-003',
                'latitude': 40.7829,
                'longitude': -73.9654,
            }
        ]

        restaurants = []
        for rest_data in restaurants_data:
            rest, created = Restaurant.objects.get_or_create(
                name=rest_data['name'],
                defaults={
                    **rest_data,
                    'added_by': admin_user,
                    'is_active': True
                }
            )
            restaurants.append(rest)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created restaurant: {rest_data["name"]}'))

        # Create NGOs
        ngos_data = [
            {
                'name': 'Food For All Foundation',
                'description': 'Dedicated to eliminating hunger in our community',
                'address': '321 Charity Lane, Community Center',
                'contact_number': '555-0201',
                'license_registration_number': 'NGO-2023-001',
                'latitude': 40.7480,
                'longitude': -73.9862,
            },
            {
                'name': 'Hope Kitchen',
                'description': 'Providing meals to those in need since 2010',
                'address': '654 Hope Street, Social District',
                'contact_number': '555-0202',
                'license_registration_number': 'NGO-2023-002',
                'latitude': 40.7614,
                'longitude': -73.9776,
            },
            {
                'name': 'Community Care Network',
                'description': 'Building stronger communities through food security',
                'address': '987 Unity Boulevard, North Side',
                'contact_number': '555-0203',
                'license_registration_number': 'NGO-2023-003',
                'latitude': 40.7829,
                'longitude': -73.9654,
            }
        ]

        ngos = []
        for ngo_data in ngos_data:
            ngo, created = NGO.objects.get_or_create(
                name=ngo_data['name'],
                defaults={
                    **ngo_data,
                    'added_by': admin_user,
                    'is_active': True
                }
            )
            ngos.append(ngo)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created NGO: {ngo_data["name"]}'))

        # Create Sample Food Donations
        donations_data = [
            {
                'donor_name': 'Golden Palace Restaurant',
                'food_type': 'Cooked Rice and Curry',
                'quantity': '50 plates',
                'location': '123 Main Street, Downtown',
                'pickup_time': '6:00 PM - 8:00 PM',
                'contact_number': '555-0101',
                'description': 'Fresh cooked meals from evening service',
                'restaurant': restaurants[0] if restaurants else None,
                'donor_type': donor_types.get('Restaurant'),
            },
            {
                'donor_name': 'Spice Garden',
                'food_type': 'Vegetarian Meals',
                'quantity': '30 portions',
                'location': '456 Oak Avenue, Midtown',
                'pickup_time': '7:00 PM - 9:00 PM',
                'contact_number': '555-0102',
                'description': 'Surplus from buffet service',
                'restaurant': restaurants[1] if len(restaurants) > 1 else None,
                'donor_type': donor_types.get('Restaurant'),
            },
            {
                'donor_name': 'John Smith',
                'food_type': 'Packaged Groceries',
                'quantity': '20 boxes',
                'location': '111 Elm Street, Suburbs',
                'pickup_time': '10:00 AM - 12:00 PM',
                'contact_number': '555-0301',
                'description': 'Non-perishable food items',
                'donor_type': donor_types.get('Individual'),
            },
            {
                'donor_name': 'Tech Corp',
                'food_type': 'Catered Lunch Leftovers',
                'quantity': '40 meals',
                'location': '222 Business Park, Corporate District',
                'pickup_time': '2:00 PM - 4:00 PM',
                'contact_number': '555-0401',
                'description': 'Leftover from company event',
                'donor_type': donor_types.get('Corporate'),
            }
        ]

        for donation_data in donations_data:
            donation, created = FoodDonation.objects.get_or_create(
                donor_name=donation_data['donor_name'],
                food_type=donation_data['food_type'],
                defaults={
                    **donation_data,
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created donation: {donation_data["food_type"]} from {donation_data["donor_name"]}'))

        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('Data seeding completed successfully!'))
        self.stdout.write(self.style.SUCCESS('='*60))
        self.stdout.write(self.style.SUCCESS('\nAdmin Credentials:'))
        self.stdout.write(self.style.SUCCESS('  Username: admin'))
        self.stdout.write(self.style.SUCCESS('  Password: admin123'))
        self.stdout.write(self.style.SUCCESS('\nAccess admin panel at: http://localhost:8000/admin/'))
