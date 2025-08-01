from extensions import db
from flask_login import UserMixin
from datetime import datetime, timedelta

class User(UserMixin, db.Model):
    __tablename__ = 'user_info'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    nric = db.Column(db.String(20), unique=True)
    is_admin = db.Column(db.Boolean, default=False)
    fines = db.relationship('Fine', backref='user', lazy=True)
    loans = db.relationship('Loan', backref='user', lazy=True)

class Branch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(200))

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(db.String(100))
    status = db.Column(db.Enum('enable', 'disable'))
    books = db.relationship('Book', backref='category_ref', lazy=True)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    category = db.Column(db.Integer, db.ForeignKey('category.id'))
    copies_owned = db.Column(db.Integer)
    isbn = db.Column(db.String(13), unique=True, nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey('author.id'))
    reservations = db.relationship('Reservation', backref='book', lazy=True)
    loans = db.relationship('Loan', backref='book', lazy=True)

class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    books = db.relationship('Book', backref='author', lazy=True)

class Inventory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    branch_id = db.Column(db.Integer, db.ForeignKey('branch.id'), nullable=False)
    total_copies = db.Column(db.Integer, default=1)
    available_copies = db.Column(db.Integer, default=1)

class Reservation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user_info.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    branch_id = db.Column(db.Integer, db.ForeignKey('branch.id'), nullable=False)
    date_reserved = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='PENDING')  # PENDING, READY, COLLECTED, CANCELLED
    expiration_date = db.Column(db.DateTime)

class Loan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user_info.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    branch_id = db.Column(db.Integer, db.ForeignKey('branch.id'))
    date_borrowed = db.Column(db.DateTime, default=datetime.utcnow)
    due_date = db.Column(db.DateTime)
    date_returned = db.Column(db.DateTime)
    renewed = db.Column(db.Boolean, default=False)

class Fine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user_info.id'), nullable=False)
    loan_id = db.Column(db.Integer, db.ForeignKey('loan.id'))
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    date_issued = db.Column(db.DateTime, default=datetime.utcnow)
    paid = db.Column(db.Boolean, default=False)
