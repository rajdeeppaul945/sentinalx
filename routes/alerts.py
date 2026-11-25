from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from routes.auth import login_required
from utils.decorators import role_required
import db

alerts_bp = Blueprint('alerts', __name__)

@alerts_bp.route('/alerts')
@login_required
def alerts_view():
    status_filter = request.args.get('status_filter', '')
    severity_filter = request.args.get('severity_filter', '')
    
    where_clauses = []
    params = []
    if status_filter:
        where_clauses.append("a.status = %s")
        params.append(status_filter)
    if severity_filter:
        where_clauses.append("a.severity = %s")
        params.append(severity_filter)
        
    where_sql = " AND ".join(where_clauses) if where_clauses else "1=1"
    
    sql = f"""
        SELECT a.*, d.hostname, u.username as assigned_user, r.rule_name 
        FROM Alerts a
        LEFT JOIN Devices d ON a.device_id = d.device_id
        LEFT JOIN Users u ON a.assigned_to = u.user_id
        LEFT JOIN DetectionRules r ON a.rule_id = r.rule_id
        WHERE {where_sql}
        ORDER BY a.created_at DESC
    """
    
    alerts = db.execute_query(sql, params)
    users = db.execute_query("SELECT * FROM Users")
    rules = db.execute_query("SELECT * FROM DetectionRules")
    
    return render_template('alerts.html', alerts=alerts, users=users, rules=rules, 
                           status_filter=status_filter, severity_filter=severity_filter)

@alerts_bp.route('/alerts/add', methods=['POST'])
@login_required
def add_alert():
    title = request.form.get('title')
    severity = request.form.get('severity')
    description = request.form.get('description')
    status = request.form.get('status')
    if session.get('role') == 'Admin':
        assigned_to = request.form.get('assigned_to')
        assigned_to = int(assigned_to) if assigned_to else None
    else:
        assigned_to = None
    rule_id = request.form.get('rule_id')
    rule_id = int(rule_id) if rule_id else None
    mitre_tactic = request.form.get('mitre_tactic')
    mitre_technique = request.form.get('mitre_technique')
    risk_score = request.form.get('risk_score', 50)
    
    sql = """
        INSERT INTO Alerts (title, severity, description, status, assigned_to, rule_id, mitre_tactic, mitre_technique, risk_score, created_at, updated_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW())
    """
    db.execute_non_query(sql, (title, severity, description, status, assigned_to, rule_id, mitre_tactic, mitre_technique, risk_score))
    
    flash("Alert created manually", "success")
    return redirect(url_for('alerts.alerts_view'))

@alerts_bp.route('/alerts/edit/<int:alert_id>', methods=['POST'])
@login_required
def edit_alert(alert_id):
    status = request.form.get('status')
    
    if session.get('role') == 'Admin':
        assigned_to = request.form.get('assigned_to')
        assigned_to = int(assigned_to) if assigned_to else None
        sql = "UPDATE Alerts SET status = %s, assigned_to = %s, updated_at = NOW() "
        if status == 'Resolved':
            sql += ", resolved_at = NOW() "
        sql += "WHERE alert_id = %s"
        db.execute_non_query(sql, (status, assigned_to, alert_id))
    else:
        # User or Analyst can only update status (Open/Close), cannot assign
        sql = "UPDATE Alerts SET status = %s, updated_at = NOW() "
        if status == 'Resolved':
            sql += ", resolved_at = NOW() "
        sql += "WHERE alert_id = %s"
        db.execute_non_query(sql, (status, alert_id))
        
    flash("Alert updated", "success")
    return redirect(url_for('alerts.alerts_view'))

@alerts_bp.route('/alerts/delete/<int:alert_id>', methods=['POST'])
@login_required
def delete_alert(alert_id):
    db.execute_non_query("DELETE FROM IncidentAlerts WHERE alert_id = %s", (alert_id,))
    db.execute_non_query("DELETE FROM Alerts WHERE alert_id = %s", (alert_id,))
    flash("Alert deleted", "success")
    return redirect(url_for('alerts.alerts_view'))
