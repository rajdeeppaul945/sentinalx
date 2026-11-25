CREATE DATABASE SX;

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
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (1, 'Failed login attempt for user admin from 192.168.1.100', DATE_SUB(NOW(), INTERVAL 0 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 1, 1, DATE_SUB(NOW(), INTERVAL 0 HOUR), 'Critical', 'security', 'Authentication', '192.168.1.100', '10.0.0.1', 10000, 443, 'TCP', 'admin', 'Allow', 'Failed login attempt for user admin from 192.168.1.100', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (2, 'Firewall denied inbound connection from 192.168.2.101 to port 443', DATE_SUB(NOW(), INTERVAL 2 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 2, 2, DATE_SUB(NOW(), INTERVAL 2 HOUR), 'High', 'security', 'Network', '192.168.2.101', '10.1.0.2', 10100, 22, 'UDP', 'jdoe', 'Deny', 'Firewall denied inbound connection from 192.168.2.101 to port 443', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (3, 'Process cmd.exe spawned by explorer.exe with elevated privileges', DATE_SUB(NOW(), INTERVAL 4 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 3, 3, DATE_SUB(NOW(), INTERVAL 4 HOUR), 'Medium', 'security', 'System', '192.168.3.102', '10.2.0.3', 10200, 3389, 'ICMP', 'root', 'Login', 'Process cmd.exe spawned by explorer.exe with elevated privileges', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (4, 'SQL query executed: SELECT * FROM users WHERE role=admin', DATE_SUB(NOW(), INTERVAL 6 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 4, 4, DATE_SUB(NOW(), INTERVAL 6 HOUR), 'Low', 'security', 'Application', '192.168.4.103', '10.0.0.4', 10300, 80, 'TCP', 'svc_account', 'Warning', 'SQL query executed: SELECT * FROM users WHERE role=admin', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (5, 'IDS Alert: Possible port scan detected from 192.168.5.104', DATE_SUB(NOW(), INTERVAL 8 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 5, 5, DATE_SUB(NOW(), INTERVAL 8 HOUR), 'Info', 'security', 'Security', '192.168.5.104', '10.1.0.5', 10400, 443, 'UDP', 'admin', 'Allow', 'IDS Alert: Possible port scan detected from 192.168.5.104', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (6, 'Successful SSH login for root from 192.168.1.105', DATE_SUB(NOW(), INTERVAL 10 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 6, 6, DATE_SUB(NOW(), INTERVAL 10 HOUR), 'Critical', 'security', 'Authentication', '192.168.1.105', '10.2.0.6', 10500, 22, 'ICMP', 'jdoe', 'Deny', 'Successful SSH login for root from 192.168.1.105', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (1, 'Windows Event 4625: Logon failure - unknown user', DATE_SUB(NOW(), INTERVAL 12 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 1, 7, DATE_SUB(NOW(), INTERVAL 12 HOUR), 'High', 'security', 'Network', '192.168.2.106', '10.0.0.7', 10600, 3389, 'TCP', 'root', 'Login', 'Windows Event 4625: Logon failure - unknown user', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (2, 'Outbound data transfer 500MB to external IP 10.1.0.8', DATE_SUB(NOW(), INTERVAL 14 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 2, 8, DATE_SUB(NOW(), INTERVAL 14 HOUR), 'Medium', 'security', 'System', '192.168.3.107', '10.1.0.8', 10700, 80, 'UDP', 'svc_account', 'Warning', 'Outbound data transfer 500MB to external IP 10.1.0.8', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (3, 'Scheduled task created: SystemUpdate.exe at startup', DATE_SUB(NOW(), INTERVAL 16 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 3, 9, DATE_SUB(NOW(), INTERVAL 16 HOUR), 'Low', 'security', 'Application', '192.168.4.108', '10.2.0.9', 10800, 443, 'ICMP', 'admin', 'Allow', 'Scheduled task created: SystemUpdate.exe at startup', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (4, 'RDP connection established from 192.168.5.109 to DC-Server-01', DATE_SUB(NOW(), INTERVAL 18 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 4, 10, DATE_SUB(NOW(), INTERVAL 18 HOUR), 'Info', 'security', 'Security', '192.168.5.109', '10.0.0.10', 10900, 22, 'TCP', 'jdoe', 'Deny', 'RDP connection established from 192.168.5.109 to DC-Server-01', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (5, 'Failed login attempt for user admin from 192.168.1.110', DATE_SUB(NOW(), INTERVAL 20 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 5, 1, DATE_SUB(NOW(), INTERVAL 20 HOUR), 'Critical', 'security', 'Authentication', '192.168.1.110', '10.1.0.11', 11000, 3389, 'UDP', 'root', 'Login', 'Failed login attempt for user admin from 192.168.1.110', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (6, 'Firewall denied inbound connection from 192.168.2.111 to port 443', DATE_SUB(NOW(), INTERVAL 22 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 6, 2, DATE_SUB(NOW(), INTERVAL 22 HOUR), 'High', 'security', 'Network', '192.168.2.111', '10.2.0.12', 11100, 80, 'ICMP', 'svc_account', 'Warning', 'Firewall denied inbound connection from 192.168.2.111 to port 443', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (1, 'Process cmd.exe spawned by explorer.exe with elevated privileges', DATE_SUB(NOW(), INTERVAL 24 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 1, 3, DATE_SUB(NOW(), INTERVAL 24 HOUR), 'Medium', 'security', 'System', '192.168.3.112', '10.0.0.13', 11200, 443, 'TCP', 'admin', 'Allow', 'Process cmd.exe spawned by explorer.exe with elevated privileges', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (2, 'SQL query executed: SELECT * FROM users WHERE role=admin', DATE_SUB(NOW(), INTERVAL 26 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 2, 4, DATE_SUB(NOW(), INTERVAL 26 HOUR), 'Low', 'security', 'Application', '192.168.4.113', '10.1.0.14', 11300, 22, 'UDP', 'jdoe', 'Deny', 'SQL query executed: SELECT * FROM users WHERE role=admin', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (3, 'IDS Alert: Possible port scan detected from 192.168.5.114', DATE_SUB(NOW(), INTERVAL 28 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 3, 5, DATE_SUB(NOW(), INTERVAL 28 HOUR), 'Info', 'security', 'Security', '192.168.5.114', '10.2.0.15', 11400, 3389, 'ICMP', 'root', 'Login', 'IDS Alert: Possible port scan detected from 192.168.5.114', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (4, 'Successful SSH login for root from 192.168.1.115', DATE_SUB(NOW(), INTERVAL 30 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 4, 6, DATE_SUB(NOW(), INTERVAL 30 HOUR), 'Critical', 'security', 'Authentication', '192.168.1.115', '10.0.0.16', 11500, 80, 'TCP', 'svc_account', 'Warning', 'Successful SSH login for root from 192.168.1.115', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (5, 'Windows Event 4625: Logon failure - unknown user', DATE_SUB(NOW(), INTERVAL 32 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 5, 7, DATE_SUB(NOW(), INTERVAL 32 HOUR), 'High', 'security', 'Network', '192.168.2.116', '10.1.0.17', 11600, 443, 'UDP', 'admin', 'Allow', 'Windows Event 4625: Logon failure - unknown user', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (6, 'Outbound data transfer 500MB to external IP 10.2.0.18', DATE_SUB(NOW(), INTERVAL 34 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 6, 8, DATE_SUB(NOW(), INTERVAL 34 HOUR), 'Medium', 'security', 'System', '192.168.3.117', '10.2.0.18', 11700, 22, 'ICMP', 'jdoe', 'Deny', 'Outbound data transfer 500MB to external IP 10.2.0.18', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (1, 'Scheduled task created: SystemUpdate.exe at startup', DATE_SUB(NOW(), INTERVAL 36 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 1, 9, DATE_SUB(NOW(), INTERVAL 36 HOUR), 'Low', 'security', 'Application', '192.168.4.118', '10.0.0.19', 11800, 3389, 'TCP', 'root', 'Login', 'Scheduled task created: SystemUpdate.exe at startup', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (2, 'RDP connection established from 192.168.5.119 to DC-Server-01', DATE_SUB(NOW(), INTERVAL 38 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 2, 10, DATE_SUB(NOW(), INTERVAL 38 HOUR), 'Info', 'security', 'Security', '192.168.5.119', '10.1.0.20', 11900, 80, 'UDP', 'svc_account', 'Warning', 'RDP connection established from 192.168.5.119 to DC-Server-01', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (3, 'Failed login attempt for user admin from 192.168.1.120', DATE_SUB(NOW(), INTERVAL 40 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 3, 1, DATE_SUB(NOW(), INTERVAL 40 HOUR), 'Critical', 'security', 'Authentication', '192.168.1.120', '10.2.0.21', 12000, 443, 'ICMP', 'admin', 'Allow', 'Failed login attempt for user admin from 192.168.1.120', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (4, 'Firewall denied inbound connection from 192.168.2.121 to port 443', DATE_SUB(NOW(), INTERVAL 42 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 4, 2, DATE_SUB(NOW(), INTERVAL 42 HOUR), 'High', 'security', 'Network', '192.168.2.121', '10.0.0.22', 12100, 22, 'TCP', 'jdoe', 'Deny', 'Firewall denied inbound connection from 192.168.2.121 to port 443', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (5, 'Process cmd.exe spawned by explorer.exe with elevated privileges', DATE_SUB(NOW(), INTERVAL 44 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 5, 3, DATE_SUB(NOW(), INTERVAL 44 HOUR), 'Medium', 'security', 'System', '192.168.3.122', '10.1.0.23', 12200, 3389, 'UDP', 'root', 'Login', 'Process cmd.exe spawned by explorer.exe with elevated privileges', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (6, 'SQL query executed: SELECT * FROM users WHERE role=admin', DATE_SUB(NOW(), INTERVAL 46 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 6, 4, DATE_SUB(NOW(), INTERVAL 46 HOUR), 'Low', 'security', 'Application', '192.168.4.123', '10.2.0.24', 12300, 80, 'ICMP', 'svc_account', 'Warning', 'SQL query executed: SELECT * FROM users WHERE role=admin', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (1, 'IDS Alert: Possible port scan detected from 192.168.5.124', DATE_SUB(NOW(), INTERVAL 48 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 1, 5, DATE_SUB(NOW(), INTERVAL 48 HOUR), 'Info', 'security', 'Security', '192.168.5.124', '10.0.0.25', 12400, 443, 'TCP', 'admin', 'Allow', 'IDS Alert: Possible port scan detected from 192.168.5.124', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (2, 'Successful SSH login for root from 192.168.1.125', DATE_SUB(NOW(), INTERVAL 50 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 2, 6, DATE_SUB(NOW(), INTERVAL 50 HOUR), 'Critical', 'security', 'Authentication', '192.168.1.125', '10.1.0.26', 12500, 22, 'UDP', 'jdoe', 'Deny', 'Successful SSH login for root from 192.168.1.125', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (3, 'Windows Event 4625: Logon failure - unknown user', DATE_SUB(NOW(), INTERVAL 52 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 3, 7, DATE_SUB(NOW(), INTERVAL 52 HOUR), 'High', 'security', 'Network', '192.168.2.126', '10.2.0.27', 12600, 3389, 'ICMP', 'root', 'Login', 'Windows Event 4625: Logon failure - unknown user', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (4, 'Outbound data transfer 500MB to external IP 10.0.0.28', DATE_SUB(NOW(), INTERVAL 54 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 4, 8, DATE_SUB(NOW(), INTERVAL 54 HOUR), 'Medium', 'security', 'System', '192.168.3.127', '10.0.0.28', 12700, 80, 'TCP', 'svc_account', 'Warning', 'Outbound data transfer 500MB to external IP 10.0.0.28', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (5, 'Scheduled task created: SystemUpdate.exe at startup', DATE_SUB(NOW(), INTERVAL 56 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 5, 9, DATE_SUB(NOW(), INTERVAL 56 HOUR), 'Low', 'security', 'Application', '192.168.4.128', '10.1.0.29', 12800, 443, 'UDP', 'admin', 'Allow', 'Scheduled task created: SystemUpdate.exe at startup', 1);
INSERT INTO RawLogs (source_id, raw_message, received_at) VALUES (6, 'RDP connection established from 192.168.5.129 to DC-Server-01', DATE_SUB(NOW(), INTERVAL 58 HOUR));
INSERT INTO NormalizedLogs (raw_log_id, source_id, device_id, timestamp, severity, facility, event_type, source_ip, dest_ip, source_port, dest_port, protocol, username, action, message, is_processed) VALUES (LAST_INSERT_ID(), 6, 10, DATE_SUB(NOW(), INTERVAL 58 HOUR), 'Info', 'security', 'Security', '192.168.5.129', '10.2.0.30', 12900, 22, 'ICMP', 'jdoe', 'Deny', 'RDP connection established from 192.168.5.129 to DC-Server-01', 1);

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
