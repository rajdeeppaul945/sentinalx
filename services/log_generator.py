import random
import time
from apscheduler.schedulers.background import BackgroundScheduler
from utils.database import fetch_one, fetch_all, execute_insert, execute_query
from services.log_normalizer import normalize_log
from services.risk_engine import calculate_risk
from services.detection_engine import check_rules

scheduler = BackgroundScheduler()

EVENT_TEMPLATES = [
    {'event_type': 'SUCCESSFUL_LOGIN', 'category': 'Authentication', 'severity': 'Low', 'message': 'User logged in successfully'},
    {'event_type': 'FAILED_LOGIN', 'category': 'Authentication', 'severity': 'Medium', 'message': 'Failed login attempt'},
    {'event_type': 'LOGOUT', 'category': 'Authentication', 'severity': 'Low', 'message': 'User logged out'},
    {'event_type': 'FIREWALL_BLOCK', 'category': 'Network', 'severity': 'Low', 'message': 'Connection blocked by firewall policy'},
    {'event_type': 'PORT_SCAN', 'category': 'Network', 'severity': 'High', 'message': 'Detected port scanning activity'},
    {'event_type': 'UNAUTHORIZED_ACCESS', 'category': 'Access', 'severity': 'High', 'message': 'Attempt to access unauthorized resource'},
    {'event_type': 'MALWARE_DETECTION', 'category': 'Endpoint', 'severity': 'Critical', 'message': 'Malware signature detected'},
    {'event_type': 'SUSPICIOUS_FILE_EXECUTION', 'category': 'Endpoint', 'severity': 'High', 'message': 'Suspicious file execution blocked'},
    {'event_type': 'PRIVILEGE_ESCALATION', 'category': 'Access', 'severity': 'Critical', 'message': 'Privilege escalation attempt detected'},
    {'event_type': 'PASSWORD_CHANGE', 'category': 'Authentication', 'severity': 'Low', 'message': 'User password changed'},
    {'event_type': 'ACCOUNT_LOCKOUT', 'category': 'Authentication', 'severity': 'Medium', 'message': 'Account locked due to multiple failed logins'}
]

USERS = ['admin', 'jdoe', 'asmith', 'root', 'service_account']
EXTERNAL_IPS = ['203.0.113.45', '198.51.100.22', '104.28.14.50', '45.33.32.156', '8.8.8.8']

def get_devices():
    return fetch_all("SELECT device_id, ip_address FROM devices WHERE status = 'Active'")

def generate_log():
    settings = fetch_one("SELECT setting_value FROM system_settings WHERE setting_name = 'automatic_log_generation'")
    if not settings or settings['setting_value'] != '1':
        return
        
    devices = get_devices()
    if not devices:
        return
        
    device = random.choice(devices)
    
    # 80% Normal, 15% Suspicious, 5% Attack Scenario
    rand_val = random.random()
    
    if rand_val > 0.95:
        # Generate attack scenario (burst of logs)
        generate_attack_scenario(device)
    else:
        # Generate single log
        template = random.choice(EVENT_TEMPLATES)
        if rand_val < 0.8:
            # Force low severity for normal
            template = random.choice([t for t in EVENT_TEMPLATES if t['severity'] == 'Low'])
        
        raw_log = {
            'source_ip': random.choice(EXTERNAL_IPS) if template['category'] == 'Network' else device['ip_address'],
            'destination_ip': device['ip_address'] if template['category'] == 'Network' else '',
            'username': random.choice(USERS) if template['category'] in ['Authentication', 'Access'] else '',
            'event_type': template['event_type'],
            'event_category': template['category'],
            'event_source': 'System Simulator',
            'message': template['message'],
            'severity': template['severity']
        }
        process_and_save_log(raw_log, device['device_id'])

def generate_attack_scenario(device):
    scenarios = ['brute_force', 'port_scan_multi', 'malware_outbreak']
    scenario = random.choice(scenarios)
    attacker_ip = random.choice(EXTERNAL_IPS)
    
    if scenario == 'brute_force':
        for _ in range(6):
            raw_log = {
                'source_ip': attacker_ip, 'destination_ip': device['ip_address'],
                'username': 'admin', 'event_type': 'FAILED_LOGIN',
                'event_category': 'Authentication', 'event_source': 'Simulator',
                'message': 'Failed login attempt', 'severity': 'Medium'
            }
            process_and_save_log(raw_log, device['device_id'])
            
    elif scenario == 'port_scan_multi':
        for _ in range(4):
            raw_log = {
                'source_ip': attacker_ip, 'destination_ip': device['ip_address'],
                'username': '', 'event_type': 'PORT_SCAN',
                'event_category': 'Network', 'event_source': 'Simulator',
                'message': 'Detected port scanning activity', 'severity': 'High'
            }
            process_and_save_log(raw_log, device['device_id'])

def process_and_save_log(raw_log, device_id):
    normalized = normalize_log(raw_log)
    risk_score = calculate_risk(normalized)
    
    query = """
    INSERT INTO logs (device_id, source_ip, destination_ip, username, event_type, event_category, event_source, message, severity, risk_score, raw_log)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    log_id = execute_insert(query, (
        device_id, normalized['source_ip'], normalized['destination_ip'], normalized['username'],
        normalized['event_type'], normalized['event_category'], normalized['event_source'],
        normalized['message'], normalized['severity'], risk_score, normalized['raw_log']
    ))
    
    if log_id:
        execute_query("UPDATE system_settings SET setting_value = %s WHERE setting_name = 'last_generated_log'", (normalized['timestamp'],))
        execute_query("UPDATE devices SET last_seen = NOW() WHERE device_id = %s", (device_id,))
        check_rules(log_id, normalized)

def start_scheduler(app):
    with app.app_context():
        if not scheduler.running:
            # Get interval
            settings = fetch_one("SELECT setting_value FROM system_settings WHERE setting_name = 'generation_interval'")
            interval = int(settings['setting_value']) if settings else 10
            
            scheduler.add_job(func=generate_log, trigger="interval", seconds=interval, id='log_gen_job', replace_existing=True)
            scheduler.start()

def update_scheduler_interval(interval):
    if scheduler.get_job('log_gen_job'):
        scheduler.reschedule_job('log_gen_job', trigger='interval', seconds=interval)
