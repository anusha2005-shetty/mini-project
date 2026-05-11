from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from models import db, Cart, Product

cart = Blueprint('cart', __name__)

@cart.route('/cart')
@login_required
def view_cart():
    items = Cart.query.filter_by(user_id=current_user.id).all()
    total = sum(item.product.price * item.quantity for item in items)
    return render_template('cart.html', items=items, total=total)

@cart.route('/cart/add/<int:product_id>')
@login_required
def add_to_cart(product_id):
    existing = Cart.query.filter_by(
        user_id=current_user.id,
        product_id=product_id
    ).first()
    if existing:
        existing.quantity += 1
    else:
        new_item = Cart(user_id=current_user.id, product_id=product_id)
        db.session.add(new_item)
    db.session.commit()
    flash('Added to cart!', 'success')
    return redirect(url_for('cart.view_cart'))

@cart.route('/cart/remove/<int:id>')
@login_required
def remove_from_cart(id):
    item = Cart.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for('cart.view_cart'))