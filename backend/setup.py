"""
Setup script for ServePlus backend.
This script automates the initial setup process.

Usage:
    python setup.py
"""

import os
import sys
import subprocess


def run_command(command, description):
    """Run a shell command and handle errors."""
    print(f"\n{'='*60}")
    print(f"⚙️  {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        print(e.stderr)
        return False


def main():
    """Main setup function."""
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║                                                            ║
    ║              ServePlus Backend Setup Script                ║
    ║                                                            ║
    ╚════════════════════════════════════════════════════════════╝
    """)

    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print("❌ Error: manage.py not found!")
        print("Please run this script from the backend directory.")
        sys.exit(1)

    # Step 1: Install dependencies
    print("\n📦 Step 1: Installing dependencies...")
    if not run_command(
        "pip install -r requirements.txt",
        "Installing Python packages"
    ):
        print("⚠️  Warning: Some packages may not have installed correctly.")
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            sys.exit(1)

    # Step 2: Run migrations
    print("\n🗄️  Step 2: Setting up database...")
    if not run_command(
        "python manage.py makemigrations",
        "Creating migrations"
    ):
        print("❌ Failed to create migrations.")
        sys.exit(1)

    if not run_command(
        "python manage.py migrate",
        "Applying migrations"
    ):
        print("❌ Failed to apply migrations.")
        sys.exit(1)

    # Step 3: Seed data
    print("\n🌱 Step 3: Seeding initial data...")
    response = input("Do you want to seed the database with sample data? (y/n): ")
    
    if response.lower() == 'y':
        if run_command(
            "python manage.py seed_data",
            "Seeding database"
        ):
            print("\n✅ Sample data created successfully!")
            print("\n📝 Admin credentials:")
            print("   Username: admin")
            print("   Password: admin123")
        else:
            print("⚠️  Seeding failed. You can create a superuser manually.")
    else:
        print("\n👤 Creating superuser...")
        print("Please follow the prompts to create an admin user:")
        os.system("python manage.py createsuperuser")

    # Step 4: Collect static files (optional)
    print("\n📁 Step 4: Static files...")
    response = input("Do you want to collect static files? (y/n): ")
    
    if response.lower() == 'y':
        run_command(
            "python manage.py collectstatic --noinput",
            "Collecting static files"
        )

    # Final message
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║                                                            ║
    ║                  ✅ Setup Complete!                        ║
    ║                                                            ║
    ╚════════════════════════════════════════════════════════════╝

    🚀 Next Steps:
    
    1. Start the development server:
       python manage.py runserver
    
    2. Access the admin panel:
       http://localhost:8000/admin/
    
    3. Test the API:
       http://localhost:8000/api/
    
    📚 Documentation:
    - ADMIN_FEATURES_GUIDE.md - Admin panel features
    - API_TESTING_GUIDE.md - API testing guide
    - README_BACKEND.md - Complete backend documentation
    
    💡 Useful Commands:
    - python manage.py runserver - Start development server
    - python manage.py shell - Open Django shell
    - python manage.py test - Run tests
    - python manage.py seed_data - Seed sample data
    
    Happy coding! 🎉
    """)


if __name__ == "__main__":
    main()
