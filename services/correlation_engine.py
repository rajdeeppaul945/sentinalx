import json
import db

def run_correlation():
    rules = db.execute_query("SELECT * FROM CorrelationRules WHERE is_active = 1")
    summary = {"rules_run": len(rules), "alerts_created": 0}
    for rule in rules:
        groups = correlate_by_rule(rule)
        summary["alerts_created"] += len(groups)
    return summary

def correlate_by_rule(rule):
    try:
        pattern = json.loads(rule['event_pattern'])
        filter_data = pattern.get('event_filter', {})
        group_by = pattern.get('group_by', 'source_ip')
        
        where_clauses = ["timestamp >= DATE_SUB(NOW(), INTERVAL %s SECOND)"]
        params = [rule['time_window_seconds']]
        
        for k, v in filter_data.items():
            where_clauses.append(f"{k} = %s")
            params.append(v)
            
        where_sql = " AND ".join(where_clauses)
        
        sql = f"""
            SELECT {group_by}, COUNT(*) as event_count, MAX(device_id) as device_id
            FROM NormalizedLogs
            WHERE {where_sql}
            GROUP BY {group_by}
            HAVING COUNT(*) >= %s
        """
        params.append(rule['min_events'])
        
        results = db.execute_query(sql, params)
        alerts_created = []
        for r in results:
            alert_sql = """
                INSERT INTO Alerts (severity, title, description, device_id, status)
                VALUES (%s, %s, %s, %s, 'Open')
            """
            title = f"Correlation: {rule['rule_name']}"
            desc = f"Grouped by {group_by}: {r[group_by]} with {r['event_count']} events"
            aid = db.execute_scalar(alert_sql, (rule['severity'], title, desc, r['device_id']))
            alerts_created.append(aid)
            
        return alerts_created
    except Exception as e:
        print(f"Error correlating rule {rule['rule_id']}: {e}")
        return []

def detect_brute_force(window_seconds=300, threshold=5):
    # Specialized brute force detection
    pass

def detect_port_scan(window_seconds=300, threshold=10):
    # Specialized port scan detection
    pass
