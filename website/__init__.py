from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from os import path

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your_secret_key_here' # For security

    # Import and Register Blueprints (Controllers)
    from .views import views
    app.register_blueprint(views, url_prefix='/')


db = SQLAlchemy()
DB_NAME = "database.db"

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dev-key-123'
    # This tells Flask where the sqlite file is located
    app.config['SQLALCHEMY_DATABASE_PATH'] = f'sqlite:///{DB_NAME}'
    
    db.init_app(app)

    from .views import views
    app.register_blueprint(views, url_prefix='/')

    # Create the database file if it doesn't exist
    from .models import User
    with app.app_context():
        db.create_all()

    return app