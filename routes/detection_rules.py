from flask import render_template
from routes import rules_bp
from utils.database import fetch_all
from utils.decorators import login_required

@rules_bp.route('/')
@login_required
def index():
    rules = fetch_all("""
        SELECT d.*, m.technique_name 
        FROM detection_rules d
        LEFT JOIN mitre_techniques m ON d.mitre_technique = m.technique_id
    """)
    return render_template('detection_rules/list.html', rules=rules)
