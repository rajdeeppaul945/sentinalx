import db

def get_severity_weight(severity):
    weights = {'Critical': 9, 'High': 7, 'Medium': 5, 'Low': 2, 'Info': 0.5}
    return weights.get(severity, 1)

def calculate_risk_score(severity, event_type, frequency=1):
    base = get_severity_weight(severity)
    
    type_mult = 1.0
    if event_type == 'Authentication': type_mult = 1.3
    elif event_type == 'Security': type_mult = 1.4
    elif event_type == 'Network': type_mult = 1.1
    elif event_type == 'Application': type_mult = 0.8
    
    freq_factor = min(1 + (frequency - 1) * 0.1, 2.0)
    final = min(base * type_mult * freq_factor, 10.0)
    return round(final, 2)

def calculate_device_risk(device_id):
    sql = """
        SELECT severity, COUNT(*) as freq 
        FROM Alerts 
        WHERE device_id = %s AND status != 'Closed' AND status != 'Resolved'
        GROUP BY severity
    """
    alerts = db.execute_query(sql, (device_id,))
    
    if not alerts:
        return 0.0
        
    total_score = 0
    for a in alerts:
        total_score += calculate_risk_score(a['severity'], 'Security', a['freq'])
        
    avg = total_score / len(alerts) if alerts else 0
    return round(min(avg, 10.0), 2)

def update_all_device_risks():
    devices = db.execute_query("SELECT device_id FROM Devices")
    for d in devices:
        score = calculate_device_risk(d['device_id'])
        db.execute_non_query("UPDATE Devices SET risk_score = %s WHERE device_id = %s", (score, d['device_id']))
    return {"updated_devices": len(devices)}
