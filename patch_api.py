with open("routes/api.py", "a") as f:
    f.write("""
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
""")
