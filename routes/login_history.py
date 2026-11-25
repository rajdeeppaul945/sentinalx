from flask import render_template
from routes import history_bp
from utils.database import fetch_all
from utils.decorators import login_required, role_required

@history_bp.route('/')
@login_required
@role_required(['Administrator', 'Security Analyst'])
def index():
    history = fetch_all("""
        SELECT h.*, u.username 
        FROM login_history h
        JOIN users u ON h.user_id = u.user_id
        ORDER BY h.login_time DESC
        LIMIT 100 OFFSET 0
    """)
    return render_template('login_history/list.html', history=history)
