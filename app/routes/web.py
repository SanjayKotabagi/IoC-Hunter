from flask import Blueprint, render_template

web_bp = Blueprint('web', __name__)

@web_bp.route('/')
def dashboard():
    return render_template('dashboard.html')

@web_bp.route('/ioc-sweep')
def ioc_sweep():
    return render_template('ioc_sweep.html')

@web_bp.route('/results')
def results():
    return render_template('results.html')
