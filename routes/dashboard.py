from flask import Blueprint, render_template, jsonify
from routes.auth import login_required
import db

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
@login_required
def index():
    stats = {
        'total_logs': db.execute_scalar("SELECT COUNT(*) FROM NormalizedLogs") or 0,
        'total_alerts': db.execute_scalar("SELECT COUNT(*) FROM Alerts") or 0,
        'total_incidents': db.execute_scalar("SELECT COUNT(*) FROM Incidents") or 0,
        'total_users': db.execute_scalar("SELECT COUNT(*) FROM Users WHERE is_active = 1") or 0,
        'critical_count': db.execute_scalar("SELECT COUNT(*) FROM Alerts WHERE severity='Critical'") or 0,
        'high_count': db.execute_scalar("SELECT COUNT(*) FROM Alerts WHERE severity='High'") or 0,
        'medium_count': db.execute_scalar("SELECT COUNT(*) FROM Alerts WHERE severity='Medium'") or 0,
        'low_count': db.execute_scalar("SELECT COUNT(*) FROM Alerts WHERE severity='Low'") or 0,
        'info_count': db.execute_scalar("SELECT COUNT(*) FROM Alerts WHERE severity='Info'") or 0,
        'open_alerts': db.execute_scalar("SELECT COUNT(*) FROM Alerts WHERE status='Open'") or 0,
        'resolved_alerts': db.execute_scalar("SELECT COUNT(*) FROM Alerts WHERE status='Resolved'") or 0
    }

    recent_alerts = db.execute_query(
        "SELECT a.*, u.username AS assigned_user "
        "FROM Alerts a "
        "LEFT JOIN Users u ON a.assigned_to = u.user_id "
        "ORDER BY a.created_at DESC LIMIT 10"
    )
    recent_logs = db.execute_query(
        "SELECT n.* "
        "FROM NormalizedLogs n "
        "ORDER BY n.timestamp DESC LIMIT 15"
    )

    severity_chart = {
        'labels': ['Critical', 'High', 'Medium', 'Low', 'Info'],
        'data': [stats['critical_count'], stats['high_count'], stats['medium_count'], stats['low_count'], stats['info_count']]
    }

    # Real timeline data: log counts per day for the last 7 days
    timeline_rows = db.execute_query("""
        SELECT DATE_FORMAT(timestamp, '%b %d') AS label, COUNT(*) AS cnt
        FROM NormalizedLogs
        WHERE timestamp >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
        GROUP BY CAST(timestamp AS DATE), DATE_FORMAT(timestamp, '%b %d')
        ORDER BY CAST(timestamp AS DATE)
    """)
    timeline_chart = {
        'labels': [r['label'] for r in timeline_rows] if timeline_rows else ['Today'],
        'data': [r['cnt'] for r in timeline_rows] if timeline_rows else [0]
    }

    return render_template('dashboard.html', stats=stats, recent_alerts=recent_alerts,
                           recent_logs=recent_logs, severity_chart=severity_chart,
                           timeline_chart=timeline_chart)

@dashboard_bp.route('/api/dashboard/stats')
@login_required
def api_stats():
    stats = {
        'total_logs': db.execute_scalar("SELECT COUNT(*) FROM NormalizedLogs") or 0,
        'total_alerts': db.execute_scalar("SELECT COUNT(*) FROM Alerts") or 0,
        'open_alerts': db.execute_scalar("SELECT COUNT(*) FROM Alerts WHERE status='Open'") or 0,
    }
    return jsonify(stats)
