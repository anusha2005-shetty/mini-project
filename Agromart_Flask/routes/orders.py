from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from models import db, Cart, Order, OrderItem

orders = Blueprint('orders', __name__)

@orders.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    items = Cart.query.filter_by(user_id=current_user.id).all()
    if not items:
        return redirect(url_for('cart.view_cart'))
    total = sum(i.product.price * i.quantity for i in items)
    if request.method == 'POST':
        address = request.form.get('address')
        payment = request.form.get('payment_method')
        upi_txn = request.form.get('upi_txn', '')
        pay_status = 'paid' if payment == 'upi' else 'pending'
        order = Order(
            user_id=current_user.id,
            total_amount=total,
            payment_method=payment,
            payment_status=pay_status,
            delivery_address=address,
            upi_transaction_id=upi_txn
        )
        db.session.add(order)
        db.session.flush()
        for item in items:
            oi = OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=item.product.price
            )
            db.session.add(oi)
            item.product.quantity -= item.quantity
            db.session.delete(item)
        db.session.commit()
        return redirect(url_for('orders.confirm', id=order.id))
    return render_template('checkout.html', items=items, total=total, user=current_user)

@orders.route('/order/confirm/<int:id>')
@login_required
def confirm(id):
    order = Order.query.get_or_404(id)
    return render_template('order_confirm.html', order=order)

@orders.route('/my-orders')
@login_required
def my_orders():
    all_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('order_history.html', orders=all_orders)