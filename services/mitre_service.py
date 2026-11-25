from utils.database import fetch_all, fetch_one

def get_mitre_mapping(event_type):
    """
    Returns the MITRE technique associated with an event type based on detection rules.
    """
    query = """
    SELECT m.technique_id, m.technique_name, m.tactic 
    FROM detection_rules d
    JOIN mitre_techniques m ON d.mitre_technique = m.technique_id
    WHERE d.event_type = %s AND d.enabled = 1
    """
    return fetch_one(query, (event_type,))
