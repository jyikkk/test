from flask import Blueprint, render_template, request
from models import Book, Inventory, Branch
from extensions import db

books_bp = Blueprint('books', __name__)

@books_bp.route('/')
def catalog():
    query = request.args.get('q')
    if query:
        books = Book.query.filter(Book.title.ilike(f"%{query}%")).all()
    else:
        books = Book.query.all()
    return render_template('books/catalog.html', books=books)
