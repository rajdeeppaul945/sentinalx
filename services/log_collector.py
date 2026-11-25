import db
import random

def collect_log(raw_message, source_id):
    sql = "INSERT INTO RawLogs (source_id, raw_message) VALUES (%s, %s)"
    raw_log_id = db.execute_scalar(sql, (source_id, raw_message))
    return raw_log_id

def collect_from_file(file_content, source_id):
    lines = file_content.splitlines()
    ids = []
    for line in lines:
        if line.strip():
            ids.append(collect_log(line.strip(), source_id))
    return ids

def simulate_sample_logs(device_id, count=20):
    sql_source = "SELECT source_id FROM LogSources WHERE device_id = %s LIMIT 1"
    source_id = db.execute_scalar(sql_source, (device_id,)) or 1
    
    actions = ['Allow', 'Deny', 'Login', 'Logout', 'Error', 'Warning']
    severities = ['Critical', 'High', 'Medium', 'Low', 'Info']
    event_types = ['Authentication', 'Network', 'System', 'Application', 'Security']
    
    for _ in range(count):
        action = random.choice(actions)
        severity = random.choice(severities)
        event_type = random.choice(event_types)
        src_ip = f"192.168.1.{random.randint(1, 254)}"
        dst_ip = f"10.0.0.{random.randint(1, 100)}"
        
        msg = f"Simulated {event_type} event: {action} from {src_ip} to {dst_ip}"
        
        raw_id = collect_log(msg, source_id)
        
        sql_norm = """
            INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, event_type, source_ip, dest_ip, action, message)
            VALUES (%s, %s, %s, NOW(), %s, %s, %s, %s, %s, %s)
        """
        db.execute_non_query(sql_norm, (raw_id, source_id, device_id, severity, event_type, src_ip, dst_ip, action, msg))

def get_raw_logs(limit=100):
    return db.execute_query("SELECT * FROM RawLogs ORDER BY received_at DESC LIMIT %s", (limit,))
