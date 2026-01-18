from flask import Blueprint, render_template, current_app

ui_bp = Blueprint('ui', __name__)

@ui_bp.route('/')
def dashboard():
    return render_template('dashboard.html')

@ui_bp.route('/phones')
def phones():
    return render_template('phones.html')

@ui_bp.route('/firmware')
def firmware():
    return render_template('firmware.html')

@ui_bp.route('/settings')
def settings():
    return render_template('settings.html')
