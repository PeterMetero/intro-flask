from flask import Blueprint, render_template, request, redirect, url_for
from .models import User
from . import db 

# Define the blueprint
views = Blueprint('views', __name__)

@views.route('/')
def index():
    return render_template("index.html")

@views.route('/dashboard')
def dashboard():
    return "<h1>This is the Dashboard Controller</h1>"


@views.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Get data from the form
        user_email = request.form.get('email')
        user_name = request.form.get('username')

        # Create a new 'Model' instance
        new_user = User(email=user_email, username=user_name)
        
        # Save to Database
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('views.index'))

    # Fetch all users from the database to show on the page
    all_users = User.query.all()
    return render_template("index.html", users=all_users)