from flask import Blueprint, render_template, redirect, url_for, request, flash
from werkzeug.security import check_password_hash
from flask_login import login_user, logout_user
from models import User
from extensions import db, login_manager

auth_bp = Blueprint('auth', __name__)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        card_or_username = request.form['username']
        password = request.form['password_hash']

        user = User.query.filter(
            (User.username == card_or_username) | 
            (User.nric == card_or_username)
        ).first()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('Logged in successfully.')
            return redirect(url_for('books.catalog'))
        else:
            flash('Invalid credentials.')

    return render_template('auth/login.html')

@auth_bp.route('/logout')
def logout():
    logout_user()
    flash('Logged out.')
    return redirect(url_for('auth.login'))
