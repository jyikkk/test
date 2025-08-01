from flask import Flask
from extensions import db, login_manager
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from auth import auth_bp
    from books import books_bp
    from reservations import reservations_bp
    from admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(reservations_bp)
    app.register_blueprint(admin_bp)

    @app.route("/health")
    def health():
        return "OK"

    return app
