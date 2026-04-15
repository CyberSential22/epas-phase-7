"""
Seed Data Script - Phase 7
Initializes the database with mandatory credentials for testing and demonstration.
Objective 5: Seed Data Script.
"""
from app import create_app, db
from app.models.user import User, UserRole

def seed_database():
    """
    Seeds the database with mandatory Admin, Department Head, and Faculty Head accounts.
    Strictly preserves the specified credentials.
    """
    app = create_app()
    with app.app_context():
        # Create database tables if they don't exist
        db.create_all()

        mandatory_users = [
            {
                'username': 'Kashif Shaikh',
                'password': 'K4sh1f@25',
                'email': 'admin@eventflow.org',
                'full_name': 'Kashif Shaikh',
                'role': UserRole.Admin,
                'department': 'Management'
            },
            {
                'username': 'The Director',
                'password': 'Dir@54321',
                'email': 'director@eventflow.org',
                'full_name': 'The Director',
                'role': UserRole.DeptHead,
                'department': 'Higher Administration'
            },
            {
                'username': 'Head of Department',
                'password': 'HoD@12345',
                'email': 'hod@eventflow.org',
                'full_name': 'Head of Department',
                'role': UserRole.Faculty, # Maps "Faculty Head" to Faculty role as per existing logic
                'department': 'Engineering'
            }
        ]

        print('--- Initializing Database Seeding ---')
        for user_data in mandatory_users:
            # Check if user already exists
            user = User.query.filter_by(username=user_data['username']).first()
            if not user:
                user = User(
                    username=user_data['username'],
                    email=user_data['email'],
                    full_name=user_data['full_name'],
                    role=user_data['role'],
                    department=user_data['department']
                )
                user.set_password(user_data['password'])
                db.session.add(user)
                print(f'Added user: {user_data["username"]} (Role: {user_data["role"].value})')
            else:
                print(f'User already exists: {user_data["username"]}')

        try:
            db.session.commit()
            print('--- Seeding Completed Successfully ---')
        except Exception as e:
            db.session.rollback()
            print(f'--- Seeding Failed: {str(e)} ---')

if __name__ == '__main__':
    seed_database()
