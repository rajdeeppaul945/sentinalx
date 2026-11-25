from flask import Blueprint, jsonify
from routes.auth import login_required
from services import detection_engine, correlation_engine, risk_scorer

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/detection/run', methods=['POST'])
@login_required
def run_detection():
    summary = detection_engine.run_detection_scan()
    return jsonify(summary)

@api_bp.route('/correlation/run', methods=['POST'])
@login_required
def run_correlation():
    summary = correlation_engine.run_correlation()
    return jsonify(summary)

@api_bp.route('/risk/update', methods=['POST'])
@login_required
def update_risk():
    summary = risk_scorer.update_all_device_risks()
    return jsonify(summary)

import db
from flask import session

@api_bp.route('/notifications', methods=['GET'])
@login_required
def get_notifications():
    if 'user_id' not in session:
        return jsonify([])
    
    # Get unread or open alerts assigned to this user
    sql = "SELECT alert_id, title, severity, created_at FROM Alerts WHERE assigned_to = %s AND status IN ('Open', 'Investigating') ORDER BY created_at DESC LIMIT 5"
    alerts = db.execute_query(sql, (session['user_id'],))
    
    # Format dates
    for a in alerts:
        if a['created_at']:
            a['created_at'] = a['created_at'].strftime('%Y-%m-%d %H:%M')
            
    return jsonify(alerts)
