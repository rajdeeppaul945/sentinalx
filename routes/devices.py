from flask import Blueprint, render_template, request, redirect, url_for, flash
from routes.auth import login_required
from utils.decorators import role_required
import db

devices_bp = Blueprint('devices', __name__)

@devices_bp.route('/devices')
@login_required
def devices_view():
    sql = """
        SELECT d.*, 
        (SELECT COUNT(*) FROM NormalizedLogs n WHERE n.device_id = d.device_id) as log_count,
        (SELECT COUNT(*) FROM Alerts a WHERE a.device_id = d.device_id) as alert_count
        FROM Devices d
        ORDER BY d.hostname
    """
    devices = db.execute_query(sql)
    return render_template('devices.html', devices=devices)

@devices_bp.route('/devices/add', methods=['POST'])
@login_required
@role_required(['Admin'])
def add_device():
    hostname = request.form.get('hostname')
    ip = request.form.get('ip_address')
    device_type = request.form.get('device_type')
    os_info = request.form.get('os_info')
    location = request.form.get('location')
    status = request.form.get('status')
    
    sql = "INSERT INTO Devices (hostname, ip_address, device_type, os_info, location, status, created_at, updated_at) VALUES (%s, %s, %s, %s, %s, %s, NOW(), NOW())"
    db.execute_non_query(sql, (hostname, ip, device_type, os_info, location, status))
    flash("Device added", "success")
    return redirect(url_for('devices.devices_view'))

@devices_bp.route('/devices/edit/<int:device_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def edit_device(device_id):
    hostname = request.form.get('hostname')
    ip = request.form.get('ip_address')
    status = request.form.get('status')
    
    db.execute_non_query("UPDATE Devices SET hostname = %s, ip_address = %s, status = %s, updated_at = NOW() WHERE device_id = %s", (hostname, ip, status, device_id))
    flash("Device updated", "success")
    return redirect(url_for('devices.devices_view'))

@devices_bp.route('/devices/delete/<int:device_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def delete_device(device_id):
    db.execute_non_query("UPDATE Devices SET status = 'Inactive', updated_at = NOW() WHERE device_id = %s", (device_id,))
    flash("Device marked as inactive", "success")
    return redirect(url_for('devices.devices_view'))
