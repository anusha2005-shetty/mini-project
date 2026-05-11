import os

class Config:
    # PostgreSQL Database
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:postgres123@localhost/agromart'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'agromart_secret_key_2025'
    UPLOAD_FOLDER = 'static/uploads/products'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max image size