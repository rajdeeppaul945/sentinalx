with open("services/log_normalizer.py", "r") as f:
    c = f.read()

import re

old_generic = """def parse_generic(message):
    return parse_syslog(message)"""

new_generic = """import csv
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
    
    return data"""

old_normalize = """    sql = \"\"\"
        INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, action, message)
        VALUES (%s, %s, %s, NOW(), %s, %s, %s, %s, %s, %s, %s)
    \"\"\"
    params = (
        raw_log_id, log['source_id'], device_id, parsed['severity'], parsed['facility'],
        parsed['event_type'], parsed['source_ip'], parsed['dest_ip'], parsed['action'], parsed['message']
    )
    return db.execute_scalar(sql, params)"""

new_normalize = """    timestamp_val = parsed.get('timestamp')
    if timestamp_val:
        sql = \"\"\"
            INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, action, message)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        \"\"\"
        params = (
            raw_log_id, log['source_id'], device_id, timestamp_val, parsed['severity'], parsed['facility'],
            parsed['event_type'], parsed['source_ip'], parsed['dest_ip'], parsed['action'], parsed['message']
        )
    else:
        sql = \"\"\"
            INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, action, message)
            VALUES (%s, %s, %s, NOW(), %s, %s, %s, %s, %s, %s, %s)
        \"\"\"
        params = (
            raw_log_id, log['source_id'], device_id, parsed['severity'], parsed['facility'],
            parsed['event_type'], parsed['source_ip'], parsed['dest_ip'], parsed['action'], parsed['message']
        )
    return db.execute_scalar(sql, params)"""

c = c.replace(old_generic, new_generic)
c = c.replace(old_normalize, new_normalize)

with open("services/log_normalizer.py", "w") as f:
    f.write(c)

print("Log parser patched")
