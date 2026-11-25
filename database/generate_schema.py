import random

schema = '''CREATE DATABASE SX;

USE SX;

CREATE TABLE Roles (
    role_id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE Users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100),
    full_name VARCHAR(100),
    role_id INT,
    is_active TINYINT(1) DEFAULT 1,
    created_at DATETIME DEFAULT NOW(),
    last_login DATETIME,
    FOREIGN KEY (role_id) REFERENCES Roles(role_id)
);

CREATE TABLE Devices (
    device_id INT AUTO_INCREMENT PRIMARY KEY,
    hostname VARCHAR(100) NOT NULL,
    ip_address VARCHAR(45) NOT NULL,
    device_type VARCHAR(50),
    os_info VARCHAR(100),
    location VARCHAR(100),
    status VARCHAR(20) DEFAULT 'Active',
    risk_score DECIMAL(5,2) DEFAULT 0,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW()
);

CREATE TABLE LogSources (
    source_id INT AUTO_INCREMENT PRIMARY KEY,
    source_name VARCHAR(100) NOT NULL,
    source_type VARCHAR(50),
    protocol VARCHAR(20),
    device_id INT,
    is_active TINYINT(1) DEFAULT 1,
    created_at DATETIME DEFAULT NOW(),
    FOREIGN KEY (device_id) REFERENCES Devices(device_id)
);

CREATE TABLE RawLogs (
    raw_log_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    source_id INT,
    raw_message TEXT NOT NULL,
    received_at DATETIME DEFAULT NOW(),
    FOREIGN KEY (source_id) REFERENCES LogSources(source_id)
);

CREATE TABLE NormalizedLogs (
    log_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    raw_log_id BIGINT,
    source_id INT,
    device_id INT,
    timestamp DATETIME NOT NULL,
    severity VARCHAR(20) NOT NULL,
    facility VARCHAR(50),
    event_type VARCHAR(50),
    source_ip VARCHAR(45),
    dest_ip VARCHAR(45),
    source_port INT,
    dest_port INT,
    protocol VARCHAR(20),
    username VARCHAR(100),
    action VARCHAR(50),
    message TEXT,
    is_processed TINYINT(1) DEFAULT 0,
    normalized_at DATETIME DEFAULT NOW(),
    FOREIGN KEY (raw_log_id) REFERENCES RawLogs(raw_log_id),
    FOREIGN KEY (source_id) REFERENCES LogSources(source_id),
    FOREIGN KEY (device_id) REFERENCES Devices(device_id)
);

CREATE TABLE MitreTactics (
    tactic_id INT AUTO_INCREMENT PRIMARY KEY,
    external_id VARCHAR(20) NOT NULL,
    tactic_name VARCHAR(100) NOT NULL,
    description TEXT
);

CREATE TABLE MitreTechniques (
    technique_id INT AUTO_INCREMENT PRIMARY KEY,
    tactic_id INT,
    external_id VARCHAR(20) NOT NULL,
    technique_name VARCHAR(100) NOT NULL,
    description TEXT,
    FOREIGN KEY (tactic_id) REFERENCES MitreTactics(tactic_id)
);

CREATE TABLE DetectionRules (
    rule_id INT AUTO_INCREMENT PRIMARY KEY,
    rule_name VARCHAR(100) NOT NULL,
    description TEXT,
    severity VARCHAR(20) NOT NULL,
    rule_logic TEXT NOT NULL,
    mitre_tactic_id INT,
    mitre_technique_id INT,
    is_active TINYINT(1) DEFAULT 1,
    created_by INT,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW(),
    FOREIGN KEY (mitre_tactic_id) REFERENCES MitreTactics(tactic_id),
    FOREIGN KEY (mitre_technique_id) REFERENCES MitreTechniques(technique_id),
    FOREIGN KEY (created_by) REFERENCES Users(user_id)
);

CREATE TABLE Alerts (
    alert_id INT AUTO_INCREMENT PRIMARY KEY,
    rule_id INT,
    log_id BIGINT,
    device_id INT,
    severity VARCHAR(20) NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) DEFAULT 'Open',
    assigned_to INT,
    mitre_tactic VARCHAR(100),
    mitre_technique VARCHAR(100),
    risk_score DECIMAL(5,2) DEFAULT 0,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW(),
    resolved_at DATETIME,
    FOREIGN KEY (rule_id) REFERENCES DetectionRules(rule_id),
    FOREIGN KEY (log_id) REFERENCES NormalizedLogs(log_id),
    FOREIGN KEY (device_id) REFERENCES Devices(device_id),
    FOREIGN KEY (assigned_to) REFERENCES Users(user_id)
);

CREATE TABLE Incidents (
    incident_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    severity VARCHAR(20) NOT NULL,
    status VARCHAR(20) DEFAULT 'Open',
    assigned_to INT,
    created_by INT,
    risk_score DECIMAL(5,2) DEFAULT 0,
    created_at DATETIME DEFAULT NOW(),
    updated_at DATETIME DEFAULT NOW(),
    closed_at DATETIME,
    FOREIGN KEY (assigned_to) REFERENCES Users(user_id),
    FOREIGN KEY (created_by) REFERENCES Users(user_id)
);

CREATE TABLE IncidentAlerts (
    incident_id INT,
    alert_id INT,
    PRIMARY KEY (incident_id, alert_id),
    FOREIGN KEY (incident_id) REFERENCES Incidents(incident_id),
    FOREIGN KEY (alert_id) REFERENCES Alerts(alert_id)
);

CREATE TABLE CorrelationRules (
    correlation_id INT AUTO_INCREMENT PRIMARY KEY,
    rule_name VARCHAR(100) NOT NULL,
    description TEXT,
    time_window_seconds INT DEFAULT 300,
    min_events INT DEFAULT 3,
    event_pattern TEXT NOT NULL,
    severity VARCHAR(20) NOT NULL,
    is_active TINYINT(1) DEFAULT 1,
    created_at DATETIME DEFAULT NOW()
);

CREATE TABLE AuditLog (
    audit_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    action VARCHAR(50) NOT NULL,
    target_type VARCHAR(50),
    target_id INT,
    details TEXT,
    timestamp DATETIME DEFAULT NOW(),
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
);

CREATE TABLE LoginHistory (
    history_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    login_time DATETIME DEFAULT NOW(),
    ip_address VARCHAR(45),
    user_agent VARCHAR(255),
    status VARCHAR(20),
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
);

-- SEED DATA --
INSERT INTO Roles (role_name) VALUES ('Admin'), ('Analyst');

INSERT INTO Users (username, password_hash, email, full_name, role_id) VALUES 
('admin', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'admin@sentinalx.local', 'System Admin', 1),
('analyst1', '20249749412d73a3f5799f6f1dcf910e7b4aa3ce4de133b1f8a63c044792a4e9', 'analyst1@sentinalx.local', 'John Doe', 2),
('analyst2', '20249749412d73a3f5799f6f1dcf910e7b4aa3ce4de133b1f8a63c044792a4e9', 'analyst2@sentinalx.local', 'Jane Smith', 2);

INSERT INTO Devices (hostname, ip_address, device_type, os_info, location, status, risk_score) VALUES
('PaloAlto-FW-01', '10.0.0.1', 'Firewall', 'PAN-OS 10.2', 'Data Center A', 'Active', 45.50),
('FortiGate-FW-02', '10.0.0.2', 'Firewall', 'FortiOS 7.2', 'Data Center B', 'Active', 32.00),
('DC-Server-01', '10.1.0.10', 'Server', 'Windows Server 2022', 'Data Center A', 'Active', 78.50),
('Web-Server-01', '10.1.0.20', 'Server', 'Ubuntu 22.04 LTS', 'Data Center A', 'Active', 85.00),
('DB-Server-01', '10.1.0.30', 'Server', 'RHEL 8.7', 'Data Center A', 'Active', 62.00),
('Mail-Server-01', '10.1.0.40', 'Server', 'Windows Server 2019', 'Data Center B', 'Active', 55.00),
('WS-Finance-01', '10.2.1.15', 'Workstation', 'Windows 11 Pro', 'Office Floor 2', 'Active', 25.00),
('WS-HR-01', '10.2.1.25', 'Workstation', 'Windows 11 Pro', 'Office Floor 2', 'Active', 18.00),
('Core-Router-01', '10.0.0.254', 'Router', 'Cisco IOS XE 17.6', 'Data Center A', 'Active', 40.00),
('Snort-IDS-01', '10.0.0.50', 'IDS/IPS', 'Snort 3 on Ubuntu', 'Data Center A', 'Active', 15.00);

INSERT INTO LogSources (source_name, source_type, protocol, device_id) VALUES
('FW01-Syslog', 'Syslog', 'UDP', 1),
('FW02-Syslog', 'Syslog', 'UDP', 2),
('DC-WinEvent', 'Windows Event', 'Agent', 3),
('Web-AppLog', 'Application', 'TCP', 4),
('DB-AuditLog', 'Application', 'TCP', 5),
('Snort-Alerts', 'Network', 'UDP', 10);

INSERT INTO MitreTactics (external_id, tactic_name, description) VALUES
('TA0043', 'Reconnaissance', 'Gather information to plan future operations'),
('TA0042', 'Resource Development', 'Establish resources for operations'),
('TA0001', 'Initial Access', 'Gain initial foothold in the network'),
('TA0002', 'Execution', 'Run malicious code'),
('TA0003', 'Persistence', 'Maintain foothold across restarts'),
('TA0004', 'Privilege Escalation', 'Gain higher-level permissions'),
('TA0005', 'Defense Evasion', 'Avoid detection'),
('TA0006', 'Credential Access', 'Steal credentials'),
('TA0007', 'Discovery', 'Explore the environment'),
('TA0008', 'Lateral Movement', 'Move through the network'),
('TA0009', 'Collection', 'Gather data of interest'),
('TA0011', 'Command and Control', 'Communicate with compromised systems'),
('TA0010', 'Exfiltration', 'Steal data'),
('TA0040', 'Impact', 'Disrupt availability or integrity');

INSERT INTO MitreTechniques (tactic_id, external_id, technique_name, description) VALUES
(1, 'T1595', 'Active Scanning', 'Scan victim infrastructure'),
(1, 'T1592', 'Gather Victim Host Information', 'Collect info about victim hosts'),
(3, 'T1078', 'Valid Accounts', 'Use legitimate credentials'),
(3, 'T1190', 'Exploit Public-Facing Application', 'Exploit web applications'),
(3, 'T1566', 'Phishing', 'Send phishing messages'),
(4, 'T1059', 'Command and Scripting Interpreter', 'Execute commands via interpreters'),
(4, 'T1204', 'User Execution', 'Rely on user action to execute'),
(5, 'T1053', 'Scheduled Task/Job', 'Abuse task scheduling'),
(5, 'T1547', 'Boot or Logon Autostart Execution', 'Auto-execute at startup'),
(6, 'T1548', 'Abuse Elevation Control Mechanism', 'Bypass elevation controls'),
(6, 'T1068', 'Exploitation for Privilege Escalation', 'Exploit software vulnerabilities'),
(7, 'T1070', 'Indicator Removal', 'Delete or modify artifacts'),
(7, 'T1036', 'Masquerading', 'Manipulate features to appear legitimate'),
(7, 'T1027', 'Obfuscated Files or Information', 'Obfuscate payloads'),
(8, 'T1110', 'Brute Force', 'Try many passwords'),
(8, 'T1003', 'OS Credential Dumping', 'Dump OS credentials'),
(8, 'T1555', 'Credentials from Password Stores', 'Extract saved passwords'),
(9, 'T1046', 'Network Service Discovery', 'Discover network services'),
(9, 'T1082', 'System Information Discovery', 'Discover system info'),
(9, 'T1018', 'Remote System Discovery', 'Discover remote systems'),
(10, 'T1021', 'Remote Services', 'Use remote services for lateral movement'),
(10, 'T1570', 'Lateral Tool Transfer', 'Transfer tools between systems'),
(11, 'T1560', 'Archive Collected Data', 'Compress data before exfil'),
(12, 'T1071', 'Application Layer Protocol', 'Use app protocols for C2'),
(12, 'T1105', 'Ingress Tool Transfer', 'Transfer tools into environment'),
(13, 'T1048', 'Exfiltration Over Alternative Protocol', 'Exfil via non-standard protocol'),
(13, 'T1041', 'Exfiltration Over C2 Channel', 'Exfil over C2'),
(14, 'T1499', 'Endpoint Denial of Service', 'DoS on endpoints'),
(14, 'T1486', 'Data Encrypted for Impact', 'Ransomware encryption');

INSERT INTO DetectionRules (rule_name, description, severity, rule_logic, mitre_tactic_id, mitre_technique_id, created_by) VALUES
('Failed Login Spike', 'Detects multiple failed login attempts indicating brute force', 'High', '{"conditions":[{"field":"event_type","operator":"equals","value":"Authentication"},{"field":"action","operator":"equals","value":"Deny"}],"logic":"AND"}', 8, 15, 1),
('Suspicious Process Execution', 'Detects cmd.exe or powershell from unusual locations', 'Medium', '{"conditions":[{"field":"event_type","operator":"equals","value":"System"},{"field":"message","operator":"contains","value":"cmd.exe"}],"logic":"AND"}', 4, 6, 1),
('Firewall Deny Surge', 'High volume of firewall denies from single source', 'High', '{"conditions":[{"field":"event_type","operator":"equals","value":"Network"},{"field":"action","operator":"equals","value":"Deny"}],"logic":"AND"}', 3, 3, 1),
('Privilege Escalation Attempt', 'Detects attempts to escalate privileges', 'Critical', '{"conditions":[{"field":"event_type","operator":"equals","value":"Security"},{"field":"message","operator":"contains","value":"privilege"}],"logic":"AND"}', 6, 10, 1),
('Data Exfiltration Indicator', 'Large outbound data transfer detected', 'Critical', '{"conditions":[{"field":"event_type","operator":"equals","value":"Network"},{"field":"message","operator":"contains","value":"exfiltration"}],"logic":"AND"}', 13, 26, 1),
('Lateral Movement via RDP', 'RDP connection from unexpected source', 'High', '{"conditions":[{"field":"event_type","operator":"equals","value":"Network"},{"field":"dest_port","operator":"equals","value":"3389"}],"logic":"AND"}', 10, 21, 1),
('Malware Signature Match', 'IDS signature match for known malware', 'Critical', '{"conditions":[{"field":"event_type","operator":"equals","value":"Security"},{"field":"message","operator":"contains","value":"malware"}],"logic":"AND"}', 4, 7, 1),
('Unauthorized Access Attempt', 'Access attempt to restricted resources', 'Medium', '{"conditions":[{"field":"event_type","operator":"equals","value":"Authentication"},{"field":"action","operator":"equals","value":"Deny"},{"field":"severity","operator":"in","value":["High","Critical"]}],"logic":"AND"}', 3, 3, 1),
('Port Scan Detection', 'Sequential port scanning detected', 'Medium', '{"conditions":[{"field":"event_type","operator":"equals","value":"Network"},{"field":"message","operator":"contains","value":"scan"}],"logic":"AND"}', 9, 18, 1),
('Credential Dumping Alert', 'Credential extraction tools detected', 'Critical', '{"conditions":[{"field":"event_type","operator":"equals","value":"Security"},{"field":"message","operator":"contains","value":"credential"}],"logic":"AND"}', 8, 16, 1);

INSERT INTO CorrelationRules (rule_name, description, time_window_seconds, min_events, event_pattern, severity) VALUES
('Brute Force Detection', 'Detects 5+ failed logins from same IP within 5 minutes', 300, 5, '{"event_filter":{"event_type":"Authentication","action":"Deny"},"group_by":"source_ip"}', 'Critical'),
('Port Scan Detection', 'Detects 10+ connections to different ports from same IP', 300, 10, '{"event_filter":{"event_type":"Network"},"group_by":"source_ip"}', 'High'),
('Distributed Attack', 'Detects many sources targeting same destination', 600, 15, '{"event_filter":{"action":"Deny"},"group_by":"dest_ip"}', 'Critical'),
('Insider Threat Pattern', 'Unusual access patterns after hours', 3600, 3, '{"event_filter":{"event_type":"Authentication","action":"Login"},"group_by":"username"}', 'High');

-- Logs section
'''

severities = ['Critical', 'High', 'Medium', 'Low', 'Info']
event_types = ['Authentication', 'Network', 'System', 'Application', 'Security']
actions = ['Allow', 'Deny', 'Login', 'Warning']
protocols = ['TCP', 'UDP', 'ICMP']
usernames = ['admin', 'jdoe', 'root', 'svc_account']
messages = [
    'Failed login attempt for user admin from {src}',
    'Firewall denied inbound connection from {src} to port 443',
    'Process cmd.exe spawned by explorer.exe with elevated privileges',
    'SQL query executed: SELECT * FROM users WHERE role=admin',
    'IDS Alert: Possible port scan detected from {src}',
    'Successful SSH login for root from {src}',
    'Windows Event 4625: Logon failure - unknown user',
    'Outbound data transfer 500MB to external IP {dst}',
    'Scheduled task created: SystemUpdate.exe at startup',
    'RDP connection established from {src} to DC-Server-01'
]
ports = [443, 22, 3389, 80]

for i in range(30):
    dev_id = (i % 10) + 1
    src_id = (i % 6) + 1
    sev = severities[i % 5]
    evt = event_types[i % 5]
    act = actions[i % 4]
    src_ip = f'192.168.{(i % 5) + 1}.{100 + i}'
    dst_ip = f'10.{(i % 3)}.0.{(i % 50) + 1}'
    msg = messages[i % 10].format(src=src_ip, dst=dst_ip)
    
    hours_ago = i * 2
    
    schema += f"INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES ({src_id}, '{msg}', DATE_SUB(NOW(), INTERVAL {hours_ago} HOUR));\n"
    
    port = ports[i % 4]
    proto = protocols[i % 3]
    user = usernames[i % 4]
    
    schema += f"INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), {src_id}, {dev_id}, DATE_SUB(NOW(), INTERVAL {hours_ago} HOUR), '{sev}', 'security', '{evt}', '{src_ip}', '{dst_ip}', {10000 + i*100}, {port}, '{proto}', '{user}', '{act}', '{msg}', 1);\n"

schema += '''
INSERT INTO Alerts (rule_id, log_id, device_id, severity, title, description, status, assigned_to, mitre_tactic, mitre_technique, risk_score, created_at) VALUES
(1, 1, 1, 'High', 'Brute Force Attack Detected', 'Multiple failed login attempts from 192.168.1.100', 'Open', 2, 'Credential Access', 'Brute Force', 8.50, DATE_SUB(NOW(), INTERVAL 1 HOUR)),
(2, 3, 3, 'Medium', 'Suspicious CMD Execution', 'cmd.exe launched from temp directory', 'Investigating', 2, 'Execution', 'Command and Scripting Interpreter', 5.50, DATE_SUB(NOW(), INTERVAL 3 HOUR)),
(3, 5, 1, 'High', 'Firewall Deny Surge', '150 denied connections from single IP in 10 minutes', 'Open', NULL, 'Initial Access', 'Exploit Public-Facing Application', 7.80, DATE_SUB(NOW(), INTERVAL 5 HOUR)),
(4, 7, 4, 'Critical', 'Privilege Escalation on Web Server', 'Unauthorized elevation to root detected', 'Investigating', 3, 'Privilege Escalation', 'Abuse Elevation Control Mechanism', 9.50, DATE_SUB(NOW(), INTERVAL 6 HOUR)),
(5, 8, 4, 'Critical', 'Data Exfiltration Alert', 'Large outbound transfer to suspicious external IP', 'Open', 2, 'Exfiltration', 'Exfiltration Over Alternative Protocol', 9.80, DATE_SUB(NOW(), INTERVAL 7 HOUR)),
(6, 10, 3, 'High', 'Lateral Movement via RDP', 'Unexpected RDP session from workstation to domain controller', 'Open', 3, 'Lateral Movement', 'Remote Services', 8.00, DATE_SUB(NOW(), INTERVAL 10 HOUR)),
(7, 12, 10, 'Critical', 'Malware Signature Match', 'Known Emotet variant signature detected by IDS', 'Investigating', 2, 'Execution', 'User Execution', 9.90, DATE_SUB(NOW(), INTERVAL 12 HOUR)),
(8, 15, 5, 'Medium', 'Unauthorized DB Access', 'Access attempt to restricted database tables', 'Resolved', 3, 'Collection', 'Archive Collected Data', 5.00, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(9, 18, 1, 'Medium', 'Port Scan from Internal Host', 'Sequential scanning of ports 1-1024', 'Closed', 2, 'Discovery', 'Network Service Discovery', 4.50, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(1, 20, 3, 'High', 'Credential Dumping Attempt', 'Mimikatz-like activity detected on DC', 'Open', NULL, 'Credential Access', 'OS Credential Dumping', 9.00, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(3, 22, 2, 'Low', 'Routine Firewall Deny', 'Normal traffic block from external scanner', 'Closed', 2, 'Reconnaissance', 'Active Scanning', 2.00, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(2, 25, 7, 'Medium', 'PowerShell Download Cradle', 'PowerShell downloading script from external URL', 'False Positive', 3, 'Execution', 'Command and Scripting Interpreter', 6.00, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(4, 28, 6, 'High', 'Email Server Anomaly', 'Unusual email forwarding rule created', 'Investigating', 2, 'Collection', 'Archive Collected Data', 7.50, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(1, 30, 4, 'High', 'SSH Brute Force', 'Multiple SSH failures targeting web server', 'Resolved', 3, 'Credential Access', 'Brute Force', 7.00, DATE_SUB(NOW(), INTERVAL 3 DAY))
;

INSERT INTO Incidents (title, description, severity, status, assigned_to, created_by, risk_score, created_at) VALUES
('Web Server Compromise Investigation', 'Multiple critical alerts on Web-Server-01 indicating potential compromise including privilege escalation and data exfiltration.', 'Critical', 'Investigating', 2, 1, 9.60, DATE_SUB(NOW(), INTERVAL 1 DAY)),
('Brute Force Campaign', 'Coordinated brute force attacks targeting multiple servers from external IP range.', 'High', 'Open', 3, 1, 8.00, DATE_SUB(NOW(), INTERVAL 2 DAY)),
('Insider Threat - Finance Dept', 'Anomalous data access patterns from Finance workstation after business hours.', 'High', 'Investigating', 2, 1, 7.50, DATE_SUB(NOW(), INTERVAL 3 DAY)),
('Ransomware Incident - HR Workstation', 'Ransomware IOCs detected on WS-HR-01 with file encryption activity.', 'Critical', 'Contained', 2, 1, 10.00, DATE_SUB(NOW(), INTERVAL 3 DAY)),
('Reconnaissance Activity', 'External scanning and enumeration activity targeting public-facing services.', 'Medium', 'Closed', 3, 1, 3.00, DATE_SUB(NOW(), INTERVAL 6 DAY));

INSERT INTO IncidentAlerts (incident_id, alert_id) VALUES
(1, 4), (1, 5),
(2, 1), (2, 10),
(3, 8),
(4, 7),
(5, 11);

INSERT INTO AuditLog (user_id, action, target_type, target_id, details) VALUES
(1, 'CREATE', 'User', 2, 'Created analyst1 account'),
(1, 'CREATE', 'User', 3, 'Created analyst2 account'),
(1, 'UPDATE', 'Alert', 2, 'Changed status to Investigating'),
(2, 'UPDATE', 'Alert', 8, 'Changed status to Resolved'),
(1, 'CREATE', 'Incident', 1, 'Created incident for web server compromise'),
(3, 'UPDATE', 'Incident', 5, 'Closed reconnaissance incident');

INSERT INTO LoginHistory (user_id, ip_address, user_agent, status) VALUES
(1, '10.2.1.100', 'Mozilla/5.0 Chrome/120', 'Success'),
(2, '10.2.1.101', 'Mozilla/5.0 Firefox/121', 'Success'),
(3, '10.2.1.102', 'Mozilla/5.0 Edge/120', 'Success'),
(1, '10.2.1.100', 'Mozilla/5.0 Chrome/120', 'Success'),
(2, '192.168.1.50', 'Mozilla/5.0 Chrome/120', 'Failed');
'''

with open('C:\\Users\\rajde\\.gemini\\antigravity\\scratch\\sentinalx\\database\\schema.sql', 'w') as f:
    f.write(schema)
