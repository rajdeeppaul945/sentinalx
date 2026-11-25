-- SENTINALX Database Creation Script (MySQL)
CREATE DATABASE IF NOT EXISTS sentiX;
USE sentiX;

-- 1. Roles Table
CREATE TABLE roles (
    role_id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(50) NOT NULL UNIQUE
);

-- 2. Users Table
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role_id INT NOT NULL,
    status VARCHAR(20) DEFAULT 'Active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(role_id)
);

-- 3. Devices Table
CREATE TABLE devices (
    device_id INT AUTO_INCREMENT PRIMARY KEY,
    device_name VARCHAR(100) NOT NULL,
    device_type VARCHAR(50) NOT NULL,
    ip_address VARCHAR(45),
    location VARCHAR(100),
    operating_system VARCHAR(50),
    status VARCHAR(20) DEFAULT 'Active',
    last_seen DATETIME DEFAULT CURRENT_TIMESTAMP,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 4. Logs Table
CREATE TABLE logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    device_id INT,
    source_ip VARCHAR(45),
    destination_ip VARCHAR(45),
    username VARCHAR(50),
    event_type VARCHAR(100),
    event_category VARCHAR(100),
    event_source VARCHAR(100),
    message TEXT,
    severity VARCHAR(20),
    risk_score INT DEFAULT 0,
    status VARCHAR(20) DEFAULT 'New',
    raw_log TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (device_id) REFERENCES devices(device_id)
);

-- 5. MITRE Techniques Table
CREATE TABLE mitre_techniques (
    technique_id VARCHAR(20) PRIMARY KEY,
    technique_name VARCHAR(255) NOT NULL,
    description TEXT,
    tactic VARCHAR(100)
);

-- 6. Detection Rules Table
CREATE TABLE detection_rules (
    rule_id INT AUTO_INCREMENT PRIMARY KEY,
    rule_name VARCHAR(100) NOT NULL,
    description TEXT,
    event_type VARCHAR(100),
    threshold INT DEFAULT 1,
    time_window INT DEFAULT 60, -- in seconds
    severity VARCHAR(20),
    mitre_technique VARCHAR(20),
    enabled BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (mitre_technique) REFERENCES mitre_techniques(technique_id)
);

-- 7. Correlation Events Table
CREATE TABLE correlation_events (
    correlation_id INT AUTO_INCREMENT PRIMARY KEY,
    correlation_name VARCHAR(100),
    description TEXT,
    source_ip VARCHAR(45),
    related_events TEXT, -- JSON string of log IDs
    severity VARCHAR(20),
    status VARCHAR(20) DEFAULT 'New',
    detected_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 8. Alerts Table
CREATE TABLE alerts (
    alert_id INT AUTO_INCREMENT PRIMARY KEY,
    rule_id INT,
    correlation_id INT,
    log_id INT,
    title VARCHAR(255),
    description TEXT,
    severity VARCHAR(20),
    risk_score INT,
    source_ip VARCHAR(45),
    status VARCHAR(20) DEFAULT 'New',
    assigned_to INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    resolved_at DATETIME,
    FOREIGN KEY (rule_id) REFERENCES detection_rules(rule_id),
    FOREIGN KEY (correlation_id) REFERENCES correlation_events(correlation_id),
    FOREIGN KEY (log_id) REFERENCES logs(log_id),
    FOREIGN KEY (assigned_to) REFERENCES users(user_id)
);

-- 9. Incidents Table
CREATE TABLE incidents (
    incident_id INT AUTO_INCREMENT PRIMARY KEY,
    incident_number VARCHAR(50) UNIQUE,
    title VARCHAR(255),
    description TEXT,
    severity VARCHAR(20),
    risk_score INT,
    status VARCHAR(20) DEFAULT 'Open',
    assigned_to INT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    resolved_at DATETIME,
    FOREIGN KEY (assigned_to) REFERENCES users(user_id)
);

-- 10. Login History Table
CREATE TABLE login_history (
    login_history_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    login_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    logout_time DATETIME,
    ip_address VARCHAR(45),
    status VARCHAR(20),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- 11. System Settings Table
CREATE TABLE system_settings (
    setting_name VARCHAR(100) PRIMARY KEY,
    setting_value VARCHAR(255)
);

-- INSERT SAMPLE DATA

INSERT INTO roles (role_name) VALUES ('Administrator'), ('Security Analyst'), ('Viewer');

INSERT INTO users (username, email, password_hash, role_id) VALUES 
('admin', 'admin@sentinalx.local', 'scrypt:32768:8:1$C0zX8sX4tB1Ywz8e$e868c227df371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371cc', 1),
('analyst1', 'analyst1@sentinalx.local', 'scrypt:32768:8:1$C0zX8sX4tB1Ywz8e$e868c227df371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371cc', 2),
('analyst2', 'analyst2@sentinalx.local', 'scrypt:32768:8:1$C0zX8sX4tB1Ywz8e$e868c227df371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371cc', 2),
('viewer1', 'viewer1@sentinalx.local', 'scrypt:32768:8:1$C0zX8sX4tB1Ywz8e$e868c227df371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371cc', 3),
('viewer2', 'viewer2@sentinalx.local', 'scrypt:32768:8:1$C0zX8sX4tB1Ywz8e$e868c227df371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371ccdf371cc', 3);

INSERT INTO system_settings (setting_name, setting_value) VALUES 
('automatic_log_generation', '0'),
('generation_interval', '10');

INSERT INTO devices (device_name, device_type, ip_address, location, operating_system) VALUES 
('DC-01', 'Server', '192.168.1.10', 'Data Center', 'Windows Server 2022'),
('FW-01', 'Firewall', '192.168.1.1', 'Edge', 'pfSense'),
('WS-01', 'Workstation', '192.168.1.101', 'Office 1', 'Windows 11'),
('WS-02', 'Workstation', '192.168.1.102', 'Office 2', 'Windows 10'),
('WEB-01', 'Server', '192.168.1.20', 'DMZ', 'Ubuntu 22.04');

INSERT INTO mitre_techniques (technique_id, technique_name, description, tactic) VALUES 
('T1110', 'Brute Force', 'Adversaries may use brute force techniques to gain access to accounts.', 'Credential Access'),
('T1078', 'Valid Accounts', 'Adversaries may obtain and abuse credentials of existing accounts.', 'Defense Evasion, Persistence, Privilege Escalation, Initial Access'),
('T1046', 'Network Service Scanning', 'Adversaries may attempt to get a listing of services running on remote hosts.', 'Discovery'),
('T1059', 'Command and Scripting Interpreter', 'Adversaries may abuse command and script interpreters to execute commands, scripts, or binaries.', 'Execution'),
('T1068', 'Exploitation for Privilege Escalation', 'Adversaries may exploit software vulnerabilities in an attempt to elevate privileges.', 'Privilege Escalation');

INSERT INTO detection_rules (rule_name, description, event_type, threshold, time_window, severity, mitre_technique) VALUES 
('Brute Force Detection', 'More than 5 failed login attempts from the same IP within 2 minutes.', 'FAILED_LOGIN', 5, 120, 'High', 'T1110'),
('Port Scan Detection', 'Multiple port scan events from the same IP within a short period.', 'PORT_SCAN', 3, 60, 'High', 'T1046'),
('Repeated Unauthorized Access', 'More than 3 unauthorized access attempts.', 'UNAUTHORIZED_ACCESS', 3, 300, 'High', 'T1078'),
('Malware Detection', 'Malware Detection event occurs.', 'MALWARE_DETECTION', 1, 60, 'Critical', 'T1059'),
('Privilege Escalation', 'Privilege escalation event occurs.', 'PRIVILEGE_ESCALATION', 1, 60, 'Critical', 'T1068'),
('Account Lockout', 'Multiple failed authentication attempts followed by account lockout.', 'ACCOUNT_LOCKOUT', 1, 60, 'Medium', 'T1110');

INSERT INTO logs (device_id, source_ip, destination_ip, username, event_type, event_category, event_source, message, severity, risk_score, status) VALUES 
(3, '192.168.1.101', '192.168.1.10', 'jdoe', 'SUCCESSFUL_LOGIN', 'Authentication', 'Windows Event Log', 'User logged in successfully', 'Low', 10, 'New'),
(2, '203.0.113.45', '192.168.1.20', NULL, 'PORT_SCAN', 'Network', 'Firewall', 'Detected port scanning activity', 'High', 70, 'New'),
(4, '192.168.1.102', '192.168.1.10', 'admin', 'FAILED_LOGIN', 'Authentication', 'Windows Event Log', 'Failed login attempt', 'Medium', 30, 'New');
