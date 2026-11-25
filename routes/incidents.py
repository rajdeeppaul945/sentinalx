from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from routes.auth import login_required
from utils.decorators import role_required
import db

incidents_bp = Blueprint('incidents', __name__)

@incidents_bp.route('/incidents')
@login_required
def incidents_view():
    sql = """
        SELECT i.*, u.username as assigned_user, c.username as creator,
        (SELECT COUNT(*) FROM IncidentAlerts ia WHERE ia.incident_id = i.incident_id) as alert_count
        FROM Incidents i
        LEFT JOIN Users u ON i.assigned_to = u.user_id
        LEFT JOIN Users c ON i.created_by = c.user_id
        ORDER BY i.created_at DESC
    """
    incidents = db.execute_query(sql)
    
    users = db.execute_query("SELECT * FROM Users")
    alerts = db.execute_query("SELECT alert_id, title FROM Alerts WHERE status = 'Open' AND alert_id NOT IN (SELECT alert_id FROM IncidentAlerts)")
    
    return render_template('incidents.html', incidents=incidents, users=users, alerts=alerts)

@incidents_bp.route('/incidents/add', methods=['POST'])
@login_required
def add_incident():
    title = request.form.get('title')
    description = request.form.get('description')
    severity = request.form.get('severity')
    if session.get('role') == 'Admin':
        assigned_to = request.form.get('assigned_to')
        assigned_to = int(assigned_to) if assigned_to else None
    else:
        assigned_to = None
    
    status = request.form.get('status')
    alerts_to_link = request.form.getlist('linked_alerts')
    
    sql = "INSERT INTO Incidents (title, description, severity, status, assigned_to, created_by, created_at, updated_at) VALUES (%s, %s, %s, %s, %s, %s, NOW(), NOW())"
    incident_id = db.execute_scalar(sql, (title, description, severity, status, assigned_to, session.get('user_id')))
    
    if incident_id and alerts_to_link:
        for aid in alerts_to_link:
            db.execute_non_query("INSERT INTO IncidentAlerts (incident_id, alert_id) VALUES (%s, %s)", (incident_id, aid))
            
    flash("Incident created", "success")
    return redirect(url_for('incidents.incidents_view'))

@incidents_bp.route('/incidents/edit/<int:incident_id>', methods=['POST'])
@login_required
def edit_incident(incident_id):
    status = request.form.get('status')
    
    if session.get('role') == 'Admin':
        assigned_to = request.form.get('assigned_to')
        assigned_to = int(assigned_to) if assigned_to else None
        sql = "UPDATE Incidents SET status = %s, assigned_to = %s, updated_at = NOW() "
        if status == 'Closed':
            sql += ", closed_at = NOW() "
        sql += "WHERE incident_id = %s"
        db.execute_non_query(sql, (status, assigned_to, incident_id))
    else:
        # Non-admin (User or Analyst) can only update status (Open/Close), cannot assign
        sql = "UPDATE Incidents SET status = %s, updated_at = NOW() "
        if status == 'Closed':
            sql += ", closed_at = NOW() "
        sql += "WHERE incident_id = %s"
        db.execute_non_query(sql, (status, incident_id))
        
    flash("Incident updated", "success")
    return redirect(url_for('incidents.incidents_view'))

@incidents_bp.route('/incidents/delete/<int:incident_id>', methods=['POST'])
@login_required
def delete_incident(incident_id):
    db.execute_non_query("DELETE FROM IncidentAlerts WHERE incident_id = %s", (incident_id,))
    db.execute_non_query("DELETE FROM Incidents WHERE incident_id = %s", (incident_id,))
    flash("Incident deleted", "success")
    return redirect(url_for('incidents.incidents_view'))
