from flask import Blueprint, render_template, redirect, url_for, request, session, flash
from .models import User, Book, Reservation, db
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return redirect(url_for('main.login'))

@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('main.book_list'))
        else:
            flash('Invalid username or password')
    return render_template('login.html')

@main.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))

@main.route('/books')
@login_required
def book_list():
    books = Book.query.all()
    return render_template('book_list.html', books=books)

@main.route('/add_to_cart/<int:book_id>')
@login_required
def add_to_cart(book_id):
    if 'cart' not in session:
        session['cart'] = []
    session['cart'].append(book_id)
    session.modified = True
    return redirect(url_for('main.book_list'))

@main.route('/cart', methods=['GET', 'POST'])
@login_required
def cart():
    cart_books = Book.query.filter(Book.id.in_(session.get('cart', []))).all()
    if request.method == 'POST':
        for book in cart_books:
            res = Reservation(user_id=current_user.id, book_id=book.id)
            db.session.add(res)
            book.available = False
        db.session.commit()
        session.pop('cart', None)
        flash('Books reserved successfully!')
        return redirect(url_for('main.book_list'))
    return render_template('cart.html', books=cart_books)
