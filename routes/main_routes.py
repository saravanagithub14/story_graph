from flask import Blueprint, render_template, request

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def dashboard():
    return render_template('dashboard.html')

@main_bp.route('/characters')
def characters():
    return render_template('characters.html')

@main_bp.route('/graph')
def graph():
    return render_template('graph.html')

@main_bp.route('/timeline')
def timeline():
    return render_template('timeline.html')

@main_bp.route('/chat')
def chat():
    return render_template('chat.html')
