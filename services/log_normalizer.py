import re
import db

def parse_syslog(message):
    data = {
        'severity': 'Info',
        'facility': 'User',
        'event_type': 'System',
        'source_ip': None,
        'dest_ip': None,
        'ports': None,
        'protocol': None,
        'username': None,
        'action': 'Unknown',
        'message': message
    }
    
    ip_pattern = r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
    ips = re.findall(ip_pattern, message)
    if len(ips) >= 1:
        data['source_ip'] = ips[0]
    if len(ips) >= 2:
        data['dest_ip'] = ips[1]
        
    if 'failed' in message.lower() or 'deny' in message.lower():
        data['action'] = 'Deny'
        data['severity'] = 'Medium'
    elif 'success' in message.lower() or 'allow' in message.lower():
        data['action'] = 'Allow'
        
    if 'login' in message.lower() or 'auth' in message.lower():
        data['event_type'] = 'Authentication'
        
    return data

import csv
from io import StringIO
def parse_generic(message):
    data = parse_syslog(message)
    
    # Try to extract timestamp using regex
    ts_match = re.search(r'\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}', message)
    if ts_match:
        data['timestamp'] = ts_match.group(0)
    
    # Try to guess CSV structure
    try:
        if ',' in message:
            f = StringIO(message)
            reader = csv.reader(f)
            row = next(reader)
            if len(row) > 4:
                for col in row:
                    c_col = col.strip()
                    c = c_col.lower()
                    if c.capitalize() in ['Critical', 'High', 'Medium', 'Low', 'Info']:
                        data['severity'] = c.capitalize()
                    elif c.capitalize() in ['Authentication', 'Network', 'System', 'Application', 'Security']:
                        data['event_type'] = c.capitalize()
                    elif c.capitalize() in ['Allow', 'Deny', 'Login', 'Logout', 'Error', 'Warning', 'Success', 'Failed']:
                        data['action'] = c.capitalize()
    except:
        pass
    
    return data

def normalize_log(raw_log_id):
    raw_log = db.execute_query("SELECT * FROM RawLogs WHERE raw_log_id = %s", (raw_log_id,))
    if not raw_log: return None
    
    log = raw_log[0]
    parsed = parse_generic(log['raw_message'])
    
    source = db.execute_query("SELECT device_id FROM LogSources WHERE source_id = %s", (log['source_id'],))
    device_id = source[0]['device_id'] if source else None
    
    timestamp_val = parsed.get('timestamp')
    if timestamp_val:
        sql = """
            INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, action, message)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            raw_log_id, log['source_id'], device_id, timestamp_val, parsed['severity'], parsed['facility'],
            parsed['event_type'], parsed['source_ip'], parsed['dest_ip'], parsed['action'], parsed['message']
        )
    else:
        sql = """
            INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, action, message)
            VALUES (%s, %s, %s, NOW(), %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            raw_log_id, log['source_id'], device_id, parsed['severity'], parsed['facility'],
            parsed['event_type'], parsed['source_ip'], parsed['dest_ip'], parsed['action'], parsed['message']
        )
    return db.execute_scalar(sql, params)

def normalize_pending():
    sql = """
        SELECT r.raw_log_id FROM RawLogs r
        LEFT JOIN NormalizedLogs n ON r.raw_log_id = n.raw_log_id
        WHERE n.log_id IS NULL
    """
    pending = db.execute_query(sql)
    count = 0
    for p in pending:
        normalize_log(p['raw_log_id'])
        count += 1
    return count
