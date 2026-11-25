import db

def get_attack_matrix():
    tactics = db.execute_query("SELECT * FROM MitreTactics")
    for tactic in tactics:
        tactic['techniques'] = db.execute_query("SELECT * FROM MitreTechniques WHERE tactic_id = %s", (tactic['tactic_id'],))
    return tactics

def get_tactic_alert_counts():
    sql = "SELECT mitre_tactic as tactic, COUNT(*) as cnt FROM Alerts WHERE mitre_tactic IS NOT NULL GROUP BY mitre_tactic"
    results = db.execute_query(sql)
    return {r['tactic']: r['cnt'] for r in results}

def get_technique_alert_counts():
    sql = "SELECT mitre_technique as tech, COUNT(*) as cnt FROM Alerts WHERE mitre_technique IS NOT NULL GROUP BY mitre_technique"
    results = db.execute_query(sql)
    return {r['tech']: r['cnt'] for r in results}

def get_alerts_for_technique(technique_id):
    tech = db.execute_query("SELECT technique_name FROM MitreTechniques WHERE technique_id = %s", (technique_id,))
    if not tech: return []
    sql = "SELECT * FROM Alerts WHERE mitre_technique = %s"
    return db.execute_query(sql, (tech[0]['technique_name'],))
