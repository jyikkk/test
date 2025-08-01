from werkzeug.security import generate_password_hash
from extensions import db
from models import User
from app import create_app

app = create_app()
app.app_context().push()

def create_default_users():
    admin = User(
        username='admin',
        password_hash=generate_password_hash('admin123'),
        is_admin=True
    )
    user1 = User(
        username='user1',
        password_hash=generate_password_hash('password123'),
        is_admin=False
    )
    # Check if users already exist to avoid duplicates
    if not User.query.filter_by(username='admin').first():
        db.session.add(admin)
    if not User.query.filter_by(username='user1').first():
        db.session.add(user1)
    db.session.commit()
    print("Default users created or already exist.")

if __name__ == '__main__':
    create_default_users()
