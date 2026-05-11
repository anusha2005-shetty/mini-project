from flask import Flask, session, redirect, url_for
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from config import Config
from models import db, User

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Language setup
@app.before_request
def set_language():
    from flask import request
    if 'lang' not in session:
        session['lang'] = 'en'
    if request.args.get('lang'):
        session['lang'] = request.args.get('lang')

# Register all routes
from routes.auth import auth
from routes.main import main
from routes.products import products
from routes.cart import cart
from routes.orders import orders
from routes.farmer import farmer
from routes.admin import admin
from routes.ml_routes import ml_bp

app.register_blueprint(auth)
app.register_blueprint(main)
app.register_blueprint(products)
app.register_blueprint(cart)
app.register_blueprint(orders)
app.register_blueprint(farmer)
app.register_blueprint(admin)
app.register_blueprint(ml_bp)

# Create all database tables
with app.app_context():
    db.create_all()
    # Create admin user if not exists
    from flask_bcrypt import generate_password_hash
    admin_user = User.query.filter_by(email='admin@agromart.com').first()
    if not admin_user:
        admin = User(
            name='Admin',
            email='admin@agromart.com',
            password=bcrypt.generate_password_hash('admin123').decode('utf-8'),
            role='admin'
        )
        farmer_user = User(
            name='Ramu Farmer',
            email='ramu@farmer.com',
            password=bcrypt.generate_password_hash('farmer123').decode('utf-8'),
            phone='9876543210',
            address='Mysuru, Karnataka',
            role='farmer'
        )
        customer = User(
            name='Suresh Kumar',
            email='suresh@gmail.com',
            password=bcrypt.generate_password_hash('customer123').decode('utf-8'),
            phone='9123456789',
            address='Bengaluru, Karnataka',
            role='customer'
        )
        db.session.add_all([admin, farmer_user, customer])
        db.session.commit()
        print("✅ Default users created!")

if __name__ == '__main__':
    app.run(debug=True, port=5000)