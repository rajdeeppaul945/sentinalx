import sys
sys.path.append('.')
import db

try:
    sql = "INSERT INTO Devices (hostname, ip_address, device_type, os_info, location, status, created_at, updated_at) VALUES (%s, %s, %s, %s, %s, %s, NOW(), NOW())"
    db.execute_non_query(sql, ("TestDevice", "10.0.0.99", "Server", "Linux", "DC1", "Active"))
    print("Device insertion successful")
except Exception as e:
    print(f"Error inserting device: {e}")

try:
    sql = "DELETE FROM Devices WHERE hostname = 'TestDevice'"
    db.execute_non_query(sql)
    print("Device deletion successful")
except Exception as e:
    print(f"Error deleting device: {e}")
