from app import app
from application.models import db, user_credentials

def create_db_and_admin():
    with app.app_context():
        db.create_all()
        print('Database tables created (if not existing).')

        email = input('Enter admin email to create (leave blank to skip admin creation): ').strip()
        if not email:
            print('Skipping admin creation.')
            return
        pwd = input('Enter admin password: ').strip()

        admin = user_credentials(email_id=email, password=pwd, role=0)
        db.session.add(admin)
        db.session.commit()
        print('Admin user created with provided credentials.')

if __name__ == '__main__':
    create_db_and_admin()