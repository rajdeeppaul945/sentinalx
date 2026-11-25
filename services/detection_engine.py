import json
import db

def evaluate_rule(rule_logic_json, log_data):
    try:
        logic = json.loads(rule_logic_json)
        conditions = logic.get('conditions', [])
        op_logic = logic.get('logic', 'AND')
        
        results = []
        for cond in conditions:
            field = cond.get('field')
            operator = cond.get('operator')
            val = cond.get('value')
            
            log_val = log_data.get(field)
            if log_val is None:
                results.append(False)
                continue
                
            log_val_str = str(log_val).lower()
            val_str = str(val).lower()
            
            if operator == 'equals':
                results.append(log_val_str == val_str)
            elif operator == 'not_equals':
                results.append(log_val_str != val_str)
            elif operator == 'contains':
                results.append(val_str in log_val_str)
            else:
                results.append(False)
                
        if op_logic == 'AND':
            return all(results) if results else False
        else:
            return any(results) if results else False
    except Exception as e:
        print(f"Error evaluating rule: {e}")
        return False

def evaluate_log(log_id):
    log_data = db.execute_query("SELECT * FROM NormalizedLogs WHERE log_id = %s", (log_id,))
    if not log_data: return []
    log_dict = log_data[0]
    
    rules = db.execute_query("SELECT * FROM DetectionRules WHERE is_active = 1")
    alert_ids = []
    
    for rule in rules:
        if evaluate_rule(rule['rule_logic'], log_dict):
            sql = """
                INSERT INTO Alerts (rule_id, log_id, device_id, severity, title, description, mitre_tactic, mitre_technique)
                VALUES (%s, %s, %s, %s, %s, %s, 
                    (SELECT tactic_name FROM MitreTactics WHERE tactic_id = %s),
                    (SELECT technique_name FROM MitreTechniques WHERE technique_id = %s)
                )
            """
            title = f"Alert: {rule['rule_name']}"
            params = (rule['rule_id'], log_id, log_dict['device_id'], rule['severity'], title, rule['description'], rule['mitre_tactic_id'], rule['mitre_technique_id'])
            alert_id = db.execute_scalar(sql, params)
            alert_ids.append(alert_id)
            
    return alert_ids

def run_detection_scan():
    logs = db.execute_query("SELECT log_id FROM NormalizedLogs WHERE is_processed = 0")
    alerts_created = 0
    for l in logs:
        alerts = evaluate_log(l['log_id'])
        alerts_created += len(alerts)
        db.execute_non_query("UPDATE NormalizedLogs SET is_processed = 1 WHERE log_id = %s", (l['log_id'],))
        
    return {"scanned": len(logs), "alerts_created": alerts_created}
