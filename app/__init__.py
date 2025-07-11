from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    from .models import User
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'supersecretkey'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'main.login'

    from .routes import main
    app.register_blueprint(main)
    
    @login_manager.user_loader  # 👈 THIS IS THE CRUCIAL PART
    def load_user(user_id):
        return User.query.get(int(user_id))

    with app.app_context():
        db.create_all()
        from .models import User, Book
        # Add sample user and books if DB empty
        if not User.query.first():
            from werkzeug.security import generate_password_hash
            user = User(username='admin', password=generate_password_hash('admin'))
            db.session.add(user)
            book1 = Book(title="Harry Potter and the Philosopher's Stone", author="J.K. Rowling", isbn="9780747532743")
            book2 = Book(title="The Great Gatsby", author="F. Scott Fitzgerald", isbn="9780743273565")
            book3 = Book(title="The Great lj", author="ljy", isbn="9780800853565")
            db.session.add_all([book1, book2, book3])
            db.session.commit()

    return app
