from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/profile')
def profile():
    return render_template('profile.html')

@main_bp.route('/contact')
def contact():
    return render_template('contact.html')

@main_bp.route('/socials')
def socialst():
    return render_template('socials.html')