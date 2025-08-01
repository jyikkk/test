from flask import Blueprint, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import Book, Reservation, Inventory
from extensions import db
from datetime import datetime, timedelta

reservations_bp = Blueprint('reservations', __name__)

@reservations_bp.route('/reserve/<int:book_id>', methods=['POST'])
@login_required
def reserve(book_id):
    branch_id = request.form['branch_id']
    inventory = Inventory.query.filter_by(book_id=book_id, branch_id=branch_id).first()
    if inventory and inventory.available_copies > 0:
        inventory.available_copies -= 1
        reservation = Reservation(
            user_id=current_user.id,
            book_id=book_id,
            branch_id=branch_id,
            status='READY',
            expiration_date=datetime.utcnow() + timedelta(days=5)
        )
        db.session.add(reservation)
        db.session.commit()
        flash('Book reserved successfully!')
    else:
        flash('No available copies at selected branch.')
    return redirect(url_for('books.catalog'))
