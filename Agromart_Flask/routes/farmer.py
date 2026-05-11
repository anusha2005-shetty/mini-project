from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from flask_login import login_required, current_user
from models import db, Product, Category, Order, OrderItem
import os, requests
from werkzeug.utils import secure_filename

farmer = Blueprint('farmer', __name__)

ALLOWED = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED

@farmer.route('/farmer')
@login_required
def dashboard():
    if current_user.role != 'farmer':
        return redirect(url_for('main.index'))
    my_products = Product.query.filter_by(farmer_id=current_user.id).all()
    categories = Category.query.all()
    return render_template('farmer_dashboard.html',
        products=my_products,
        categories=categories
    )

@farmer.route('/farmer/add', methods=['POST'])
@login_required
def add_product():
    if current_user.role != 'farmer':
        return redirect(url_for('main.index'))
    name_en  = request.form.get('name_en')
    name_kn  = request.form.get('name_kn')
    desc_en  = request.form.get('desc_en')
    desc_kn  = request.form.get('desc_kn')
    cat_id   = request.form.get('category_id')
    price    = float(request.form.get('price'))
    qty      = int(request.form.get('quantity'))
    unit     = request.form.get('unit')
    image    = 'default.jpg'
    if 'image' in request.files:
        file = request.files['image']
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join('static/uploads/products', filename))
            image = filename
    product = Product(
        farmer_id=current_user.id,
        category_id=cat_id,
        name_en=name_en, name_kn=name_kn,
        description_en=desc_en, description_kn=desc_kn,
        price=price, quantity=qty,
        unit=unit, image=image
    )
    db.session.add(product)
    db.session.commit()
    flash('Product added! Waiting for admin approval.', 'success')
    return redirect(url_for('farmer.dashboard'))