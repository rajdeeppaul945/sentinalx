import sys
sys.path.append('.')
import db

try:
    sql = """
        INSERT INTO NormalizedLogs (device_id, timestamp, severity, event_type, source_ip, dest_ip, protocol, username, action, message, is_processed)
        VALUES (%s, NOW(), %s, %s, %s, %s, %s, %s, %s, %s, 1)
    """
    db.execute_non_query(sql, (1, "High", "Network", "1.1.1.1", "2.2.2.2", "TCP", "admin", "Allow", "Test message"))
    print("Log insertion successful")
except Exception as e:
    print(f"Error inserting log: {e}")

try:
    sql = "DELETE FROM NormalizedLogs WHERE message = 'Test message'"
    db.execute_non_query(sql)
    print("Log deletion successful")
except Exception as e:
    print(f"Error deleting log: {e}")
