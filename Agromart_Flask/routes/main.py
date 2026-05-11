from flask import Blueprint, render_template, session
from models import Product, Category, User

main = Blueprint('main', __name__)

@main.route('/')
def index():
    products = Product.query.filter_by(status='active').limit(8).all()
    categories = Category.query.all()
    farmers_count = User.query.filter_by(role='farmer').count()
    products_count = Product.query.filter_by(status='active').count()
    return render_template('index.html',
        products=products,
        categories=categories,
        farmers_count=farmers_count,
        products_count=products_count
    )