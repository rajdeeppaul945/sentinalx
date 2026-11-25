def calculate_risk(log_data):
    """
    Calculates risk score based on event severity and other factors.
    """
    base_score = 0
    severity = log_data.get('severity', 'Low')
    
    if severity == 'Low':
        base_score = 15
    elif severity == 'Medium':
        base_score = 40
    elif severity == 'High':
        base_score = 70
    elif severity == 'Critical':
        base_score = 95
        
    # We can add more factors here, like source IP reputation or time of day
    
    return min(base_score, 100)
