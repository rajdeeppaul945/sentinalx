from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from routes.auth import login_required
from utils.decorators import role_required
import db
from services import log_collector, log_normalizer

logs_bp = Blueprint('logs', __name__)

@logs_bp.route('/logs')
@login_required
def logs_view():
    search = request.args.get('search', '')
    severity = request.args.get('severity', '')
    event_type = request.args.get('event_type', '')
    date_from = request.args.get('date_from', '')
    date_to = request.args.get('date_to', '')
    page = int(request.args.get('page', 1))
    
    where_clauses = []
    params = []
    
    if search:
        where_clauses.append("(message LIKE %s OR source_ip LIKE %s OR dest_ip LIKE %s)")
        params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])
    if severity:
        where_clauses.append("severity = %s")
        params.append(severity)
    if event_type:
        where_clauses.append("event_type = %s")
        params.append(event_type)
        
    where_sql = " AND ".join(where_clauses) if where_clauses else "1=1"
    
    offset = (page - 1) * 25
    
    sql = f"""
        SELECT n.*, d.hostname 
        FROM NormalizedLogs n LEFT JOIN Devices d ON n.device_id = d.device_id
        WHERE {where_sql}
        ORDER BY timestamp DESC
        LIMIT 25 OFFSET %s
    """
    
    count_sql = f"SELECT COUNT(*) FROM NormalizedLogs WHERE {where_sql}"
    
    logs = db.execute_query(sql, params + [offset])
    total_count = db.execute_scalar(count_sql, params)
    
    devices = db.execute_query("SELECT * FROM Devices")
    
    return render_template('logs.html', logs=logs, devices=devices, 
                           search_query=search, severity_filter=severity, 
                           event_type_filter=event_type, date_from=date_from, date_to=date_to,
                           page=page, total_pages=(total_count//25)+1, total_count=total_count)

@logs_bp.route('/logs/add', methods=['POST'])
@login_required
@role_required(['Admin'])
def add_log():
    severity = request.form.get('severity')
    event_type = request.form.get('event_type')
    device_id = request.form.get('device_id')
    device_id = int(device_id) if device_id else None
    source_ip = request.form.get('source_ip')
    dest_ip = request.form.get('dest_ip')
    protocol = request.form.get('protocol')
    username = request.form.get('username')
    action = request.form.get('action')
    message = request.form.get('message')
    
    sql = """
        INSERT INTO NormalizedLogs (device_id, timestamp, severity, event_type, source_ip, dest_ip, protocol, username, action, message, is_processed)
        VALUES (%s, NOW(), %s, %s, %s, %s, %s, %s, %s, %s, 1)
    """
    db.execute_non_query(sql, (device_id, severity, event_type, source_ip, dest_ip, protocol, username, action, message))
    
    flash("Log added successfully", "success")
    return redirect(url_for('logs.logs_view'))

@logs_bp.route('/logs/edit/<int:log_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def edit_log(log_id):
    # Edit log
    return redirect(url_for('logs.logs_view'))

@logs_bp.route('/logs/delete/<int:log_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def delete_log(log_id):
    db.execute_non_query("UPDATE Alerts SET log_id = NULL WHERE log_id = %s", (log_id,))
    db.execute_non_query("DELETE FROM NormalizedLogs WHERE log_id = %s", (log_id,))
    flash("Log deleted", "success")
    return redirect(url_for('logs.logs_view'))

@logs_bp.route('/logs/upload', methods=['POST'])
@login_required
@role_required(['Admin'])
def upload_logs():
    if 'log_file' not in request.files:
        flash('No file uploaded', 'danger')
        return redirect(url_for('logs.logs_view'))
    file = request.files['log_file']
    if file.filename == '':
        flash('No selected file', 'danger')
        return redirect(url_for('logs.logs_view'))
        
    content = file.read().decode('utf-8')
    log_collector.collect_from_file(content, 1)
    imported = log_normalizer.normalize_pending()
    flash(f"Imported and normalized {imported} logs successfully.", "success")
    return redirect(url_for('logs.logs_view'))

@logs_bp.route('/logs/normalize', methods=['POST'])
@login_required
@role_required(['Admin'])
def normalize_logs():
    imported = log_normalizer.normalize_pending()
    flash(f"Normalized {imported} pending logs.", "success")
    return jsonify({"status": "success", "imported": imported})

@logs_bp.route('/logs/simulate', methods=['POST'])
@login_required
@role_required(['Admin'])
def simulate_logs():
    log_collector.simulate_sample_logs(1, 10)
    flash("Simulated logs generated.", "success")
    return redirect(url_for('logs.logs_view'))

@logs_bp.route('/logs/search')
@login_required
def search_logs_api():
    return jsonify([])
