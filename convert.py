import os
import re
import glob

def fix_sql_server_to_mysql():
    base_dir = r"C:\Users\rajde\.gemini\antigravity\scratch\sentinalx"
    files = glob.glob(os.path.join(base_dir, "routes", "*.py")) + glob.glob(os.path.join(base_dir, "services", "*.py"))
    
    for filepath in files:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        # 1. Parameter placeholders: ? -> %s
        content = content.replace("?", "%s")
        
        # 2. GETDATE() -> NOW()
        content = content.replace("GETDATE()", "NOW()")
        
        # 4. DATEADD(DAY, -N, NOW()) -> DATE_SUB(NOW(), INTERVAL N DAY) (we already replaced GETDATE with NOW)
        content = re.sub(r"DATEADD\(\s*DAY\s*,\s*-(\d+)\s*,\s*NOW\(\)\s*\)", r"DATE_SUB(NOW(), INTERVAL \1 DAY)", content, flags=re.IGNORECASE)
        
        # 5. DATEADD(HOUR, -N, NOW()) -> DATE_SUB(NOW(), INTERVAL N HOUR)
        content = re.sub(r"DATEADD\(\s*HOUR\s*,\s*-(\d+)\s*,\s*NOW\(\)\s*\)", r"DATE_SUB(NOW(), INTERVAL \1 HOUR)", content, flags=re.IGNORECASE)
        
        # 6. DATEADD(second, -%s, NOW()) -> DATE_SUB(NOW(), INTERVAL %s SECOND)
        content = re.sub(r"DATEADD\(\s*second\s*,\s*-(%s)\s*,\s*NOW\(\)\s*\)", r"DATE_SUB(NOW(), INTERVAL \1 SECOND)", content, flags=re.IGNORECASE)
        
        # 7. FORMAT(CAST(timestamp AS DATE), 'MMM dd') -> DATE_FORMAT(timestamp, '%b %d')
        content = content.replace("FORMAT(CAST(timestamp AS DATE), 'MMM dd')", "DATE_FORMAT(timestamp, '%b %d')")
        
        # 8. CAST(NOW() AS DATE) -> CURDATE()
        content = content.replace("CAST(NOW() AS DATE)", "CURDATE()")
        
        # Fix FETCH NEXT
        content = re.sub(r"OFFSET\s+(\d+|%s)\s+ROWS\s+FETCH\s+NEXT\s+(\d+|%s)\s+ROWS\s+ONLY", r"LIMIT \2 OFFSET \1", content, flags=re.IGNORECASE)

        # Fix OUTPUT INSERTED.xxx
        content = re.sub(r"\s*OUTPUT\s+INSERTED\.[a-zA-Z0-9_]+", "", content, flags=re.IGNORECASE)
        
        # Manual replacements for SELECT TOP
        
        # Case 1: dashboard.py
        # "SELECT TOP 10 a.*, d.hostname AS device_hostname "
        # "FROM Alerts a LEFT JOIN Devices d ON a.device_id = d.device_id "
        # "ORDER BY a.created_at DESC"
        content = content.replace(
            '"SELECT TOP 10 a.*, d.hostname AS device_hostname "\n        "FROM Alerts a LEFT JOIN Devices d ON a.device_id = d.device_id "\n        "ORDER BY a.created_at DESC"',
            '"SELECT a.*, d.hostname AS device_hostname "\n        "FROM Alerts a LEFT JOIN Devices d ON a.device_id = d.device_id "\n        "ORDER BY a.created_at DESC LIMIT 10"'
        )
        content = content.replace(
            '"SELECT TOP 15 n.*, d.hostname AS device_hostname "\n        "FROM NormalizedLogs n LEFT JOIN Devices d ON n.device_id = d.device_id "\n        "ORDER BY n.timestamp DESC"',
            '"SELECT n.*, d.hostname AS device_hostname "\n        "FROM NormalizedLogs n LEFT JOIN Devices d ON n.device_id = d.device_id "\n        "ORDER BY n.timestamp DESC LIMIT 15"'
        )
        content = content.replace(
            "SELECT TOP 5 d.hostname, d.risk_score, COUNT(n.log_id) as log_count \n        FROM Devices d LEFT JOIN NormalizedLogs n ON d.device_id = n.device_id\n        GROUP BY d.hostname, d.risk_score ORDER BY log_count DESC",
            "SELECT d.hostname, d.risk_score, COUNT(n.log_id) as log_count \n        FROM Devices d LEFT JOIN NormalizedLogs n ON d.device_id = n.device_id\n        GROUP BY d.hostname, d.risk_score ORDER BY log_count DESC LIMIT 5"
        )
        content = content.replace(
            "SELECT TOP 5 r.rule_name, COUNT(a.alert_id) as alert_count\n        FROM DetectionRules r LEFT JOIN Alerts a ON r.rule_id = a.rule_id\n        GROUP BY r.rule_name ORDER BY alert_count DESC",
            "SELECT r.rule_name, COUNT(a.alert_id) as alert_count\n        FROM DetectionRules r LEFT JOIN Alerts a ON r.rule_id = a.rule_id\n        GROUP BY r.rule_name ORDER BY alert_count DESC LIMIT 5"
        )
        
        # Case 3: log_generator.py
        content = content.replace(
            '"SELECT TOP 1 source_id FROM LogSources WHERE device_id = %s"',
            '"SELECT source_id FROM LogSources WHERE device_id = %s LIMIT 1"'
        )
        
        # Case 4: log_collector.py
        content = content.replace(
            '"SELECT TOP (%s) * FROM RawLogs ORDER BY received_at DESC"',
            '"SELECT * FROM RawLogs ORDER BY received_at DESC LIMIT %s"'
        )
        
        # Catch any remaining TOP just in case
        # Wait, the regex `OFFSET \d+ ROWS...` has `%s` inside it from replacing `?`. So `%s` is fine.
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

if __name__ == '__main__':
    fix_sql_server_to_mysql()
