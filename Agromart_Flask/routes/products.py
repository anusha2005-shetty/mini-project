from flask import Blueprint, render_template, request, session
from models import db, Product, Category, ProductView
from flask_login import current_user

products = Blueprint('products', __name__)

@products.route('/products')
def all_products():
    query = Product.query.filter_by(status='active')
    cat_id = request.args.get('cat')
    search = request.args.get('search')
    sort   = request.args.get('sort')
    if cat_id:
        query = query.filter_by(category_id=cat_id)
    if search:
        query = query.filter(
            Product.name_en.ilike(f'%{search}%') |
            Product.name_kn.ilike(f'%{search}%')
        )
    if sort == 'low':
        query = query.order_by(Product.price.asc())
    elif sort == 'high':
        query = query.order_by(Product.price.desc())
    else:
        query = query.order_by(Product.id.desc())
    all_prods = query.all()
    categories = Category.query.all()
    return render_template('products.html',
        products=all_prods,
        categories=categories
    )

@products.route('/product/<int:id>')
def single_product(id):
    product = Product.query.get_or_404(id)
    # Log view for ML
    if current_user.is_authenticated:
        view = ProductView(user_id=current_user.id, product_id=id)
    else:
        view = ProductView(product_id=id)
    db.session.add(view)
    db.session.commit()
    # ML Recommendations
    recommendations = Product.query.filter(
        Product.category_id == product.category_id,
        Product.id != id,
        Product.status == 'active'
    ).limit(4).all()
    return render_template('single_product.html',
        product=product,
        recommendations=recommendations
    )