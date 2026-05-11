from flask import Blueprint, render_template, redirect, url_for, request
from flask_login import login_required, current_user
from models import db, User, Product, Order

admin = Blueprint('admin', __name__)

@admin.route('/admin')
@login_required
def dashboard():
    if current_user.role != 'admin':
        return redirect(url_for('main.index'))
    stats = {
        'users': User.query.count(),
        'farmers': User.query.filter_by(role='farmer').count(),
        'products': Product.query.filter_by(status='active').count(),
        'orders': Order.query.count(),
        'pending': Product.query.filter_by(status='pending').count(),
    }
    pending = Product.query.filter_by(status='pending').all()
    all_orders = Order.query.order_by(Order.created_at.desc()).limit(20).all()
    return render_template('admin_dashboard.html',
        stats=stats, pending=pending, orders=all_orders
    )

@admin.route('/admin/approve/<int:id>')
@login_required
def approve(id):
    p = Product.query.get_or_404(id)
    p.status = 'active'
    db.session.commit()
    return redirect(url_for('admin.dashboard'))

@admin.route('/admin/reject/<int:id>')
@login_required
def reject(id):
    p = Product.query.get_or_404(id)
    p.status = 'inactive'
    db.session.commit()
    return redirect(url_for('admin.dashboard'))

@admin.route('/admin/order/<int:id>/<status>')
@login_required
def update_order(id, status):
    o = Order.query.get_or_404(id)
    o.order_status = status
    db.session.commit()
    return redirect(url_for('admin.dashboard'))