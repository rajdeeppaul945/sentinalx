import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from doc_helpers import (
    apply_table_styles, add_heading_1, add_heading_2, add_heading_3, 
    add_paragraph, add_bullet, add_image_with_caption
)

def add_toc_item(doc, title, page_str, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    
    if level == 1:
        p.paragraph_format.left_indent = Inches(0.0)
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        r_t = p.add_run(title)
        r_t.font.size = Pt(11)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(0, 0, 0)
        
        r_p = p.add_run(f"\t{page_str}")
        r_p.font.size = Pt(11)
        r_p.font.bold = True
        r_p.font.color.rgb = RGBColor(0, 0, 0)
    elif level == 2:
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(1.5)
        r_t = p.add_run(title)
        r_t.font.size = Pt(10)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(0, 0, 0)
        
        r_p = p.add_run(f"\t{page_str}")
        r_p.font.size = Pt(10)
        r_p.font.bold = False
        r_p.font.color.rgb = RGBColor(0, 0, 0)
    else:  # level 3
        p.paragraph_format.left_indent = Inches(0.50)
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r_t = p.add_run(title)
        r_t.font.size = Pt(9.5)
        r_t.font.bold = False
        r_t.font.color.rgb = RGBColor(0, 0, 0)
        
        r_p = p.add_run(f"\t{page_str}")
        r_p.font.size = Pt(9.5)
        r_p.font.bold = False
        r_p.font.color.rgb = RGBColor(0, 0, 0)
    return p

def build_document():
    doc = docx.Document()

    # Set Margins (1 inch all sides)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # ==========================================
    # COVER / TITLE SECTION
    # ==========================================
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(36)
    p_title.paragraph_format.space_after = Pt(12)
    r_title = p_title.add_run("SENTINALX SIEM")
    r_title.font.size = Pt(28)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0, 0, 0)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(24)
    r_sub = p_sub.add_run("Centralized Log Management, Security Analytics & Incident Response System")
    r_sub.font.size = Pt(14)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(0, 0, 0)

    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj.paragraph_format.space_after = Pt(40)
    r_proj = p_proj.add_run("Project Documentation\nMaster of Computer Applications (MCA) – 2nd Semester\nSubject: Advanced Database Management Systems (ADBMS) & Cybersecurity")
    r_proj.font.size = Pt(12)
    r_proj.font.color.rgb = RGBColor(0, 0, 0)

    # Divider line
    p_div = doc.add_paragraph()
    p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_div.paragraph_format.space_after = Pt(30)
    r_div = p_div.add_run("____________________________________________________________")
    r_div.font.color.rgb = RGBColor(0, 0, 0)

    doc.add_page_break()

    # ==========================================
    # DETAILED TABLE OF CONTENTS WITH SUB-TOPICS
    # ==========================================
    p_toc_header = doc.add_paragraph()
    p_toc_header.paragraph_format.space_before = Pt(12)
    p_toc_header.paragraph_format.space_after = Pt(12)
    r_toc = p_toc_header.add_run("TABLE OF CONTENTS")
    r_toc.font.size = Pt(18)
    r_toc.font.bold = True
    r_toc.font.color.rgb = RGBColor(0, 0, 0)

    # Header Row
    p_th = doc.add_paragraph()
    p_th.paragraph_format.space_after = Pt(6)
    p_th.paragraph_format.tab_stops.add_tab_stop(Inches(6.5), WD_TAB_ALIGNMENT.RIGHT)
    r_th1 = p_th.add_run("Section / Topic & Sub-topics")
    r_th1.font.bold = True
    r_th1.font.size = Pt(11)
    r_th1.font.color.rgb = RGBColor(0, 0, 0)
    r_th2 = p_th.add_run("\tPage No.")
    r_th2.font.bold = True
    r_th2.font.size = Pt(11)
    r_th2.font.color.rgb = RGBColor(0, 0, 0)

    # 1. Introduction
    add_toc_item(doc, "1. Introduction", "1", level=1)
    add_toc_item(doc, "1.1 Background & Context", "1", level=2)
    add_toc_item(doc, "1.1.1 Role of Digital Logs in Modern Computing", "1", level=3)
    add_toc_item(doc, "1.1.2 Limitations of Manual Log Inspection", "1", level=3)
    add_toc_item(doc, "1.2 The Core Problem", "1", level=2)
    add_toc_item(doc, "1.2.1 Log Heterogeneity & Scattered Silos", "1", level=3)
    add_toc_item(doc, "1.2.2 High Volume Threat Blind Spots", "2", level=3)
    add_toc_item(doc, "1.3 What is SENTINALX?", "2", level=2)
    add_toc_item(doc, "1.3.1 Definition & SIEM Paradigm", "2", level=3)
    add_toc_item(doc, "1.3.2 Centralized Logging and Triage Philosophy", "2", level=3)
    add_toc_item(doc, "1.4 Project Purpose & Scope", "2", level=2)
    add_toc_item(doc, "1.4.1 Primary Objectives & Expected Outcomes", "2", level=3)
    add_toc_item(doc, "1.4.2 Boundaries & Academic Context (MCA 2nd Sem ADBMS)", "3", level=3)

    # 2. Functional Overview
    add_toc_item(doc, "2. Functional Overview", "3", level=1)
    add_toc_item(doc, "2.1 User Authentication and Role-Based Access Control (RBAC)", "3", level=2)
    add_toc_item(doc, "2.1.1 Cryptographic Password Security (SHA-256)", "3", level=3)
    add_toc_item(doc, "2.1.2 Administrator Capabilities & Privileges", "3", level=3)
    add_toc_item(doc, "2.1.3 Security Analyst Capabilities & Operational Boundaries", "4", level=3)
    add_toc_item(doc, "2.2 Centralized Log Normalization and Monitoring", "4", level=2)
    add_toc_item(doc, "2.2.1 Parsing & Standardizing Raw Heterogeneous Formats", "4", level=3)
    add_toc_item(doc, "2.2.2 Core Normalized Event Fields & Attributes", "4", level=3)
    add_toc_item(doc, "2.3 Threat Alerts Management", "4", level=2)
    add_toc_item(doc, "2.3.1 Threat Detection & Scoring (0 to 100 Risk Metric)", "5", level=3)
    add_toc_item(doc, "2.3.2 Alert Lifecycle Progression (Open, Investigating, Resolved)", "5", level=3)
    add_toc_item(doc, "2.4 Security Incidents Workflow", "5", level=2)
    add_toc_item(doc, "2.4.1 Case Aggregation & Multi-Alert Linkage", "5", level=3)
    add_toc_item(doc, "2.4.2 Incident Investigation & Mitigation Tracking", "5", level=3)
    add_toc_item(doc, "2.5 In-Browser SQL Query Editor & Schema Viewer", "5", level=2)
    add_toc_item(doc, "2.5.1 Direct In-Browser Query Execution Engine", "6", level=3)
    add_toc_item(doc, "2.5.2 Dynamic Information Schema Inspection Sidebar", "6", level=3)
    add_toc_item(doc, "2.6 System Settings and Dynamic SOC Themes", "6", level=2)
    add_toc_item(doc, "2.6.1 Multi-Theme Engine (Light, SOC Dark Room, Cyber Blue)", "6", level=3)
    add_toc_item(doc, "2.6.2 Client-Side Persistence via LocalStorage", "6", level=3)

    # 3. System Architecture
    add_toc_item(doc, "3. System Architecture (3 Schema Architecture)", "7", level=1)
    add_toc_item(doc, "3.1 Architectural Principles of 3-Schema Model", "7", level=2)
    add_toc_item(doc, "3.1.1 ANSI/SPARC Framework Overview", "7", level=3)
    add_toc_item(doc, "3.1.2 Concept of Data Independence in ADBMS", "7", level=3)
    add_toc_item(doc, "3.2 External Level (View Schema)", "8", level=2)
    add_toc_item(doc, "3.2.1 Security Operations Dashboard External View", "8", level=3)
    add_toc_item(doc, "3.2.2 Analyst Role-Restricted View Schema", "8", level=3)
    add_toc_item(doc, "3.2.3 Administrator Database Query View Schema", "8", level=3)
    add_toc_item(doc, "3.2.4 Logical Data Independence Implementation", "8", level=3)
    add_toc_item(doc, "3.3 Conceptual Level (Logical Schema)", "8", level=2)
    add_toc_item(doc, "3.3.1 Entity Identification & Logical Relational Model", "8", level=3)
    add_toc_item(doc, "3.3.2 Foreign Key Mapping & Relational Constraints", "9", level=3)
    add_toc_item(doc, "3.3.3 Semantic Integrity & Normalization Standards", "9", level=3)
    add_toc_item(doc, "3.4 Internal Level (Physical Schema)", "9", level=2)
    add_toc_item(doc, "3.4.1 MySQL InnoDB Storage Engine Mechanics", "9", level=3)
    add_toc_item(doc, "3.4.2 B-Tree Index Allocation on Primary Identifiers", "9", level=3)
    add_toc_item(doc, "3.4.3 Data Type Selection & Storage Optimization", "9", level=3)
    add_toc_item(doc, "3.4.4 Physical Data Independence Implementation", "9", level=3)
    add_toc_item(doc, "3.5 Three-Schema Architecture Component Comparison", "9", level=2)

    # 4. Data Validation
    add_toc_item(doc, "4. Data Validation (if any)", "10", level=1)
    add_toc_item(doc, "4.1 Frontend / Client-Side Validation", "10", level=2)
    add_toc_item(doc, "4.1.1 Mandatory Form Field Checks", "10", level=3)
    add_toc_item(doc, "4.1.2 Email & Pattern Format Verification", "10", level=3)
    add_toc_item(doc, "4.1.3 Password Consistency & Matching", "10", level=3)
    add_toc_item(doc, "4.2 Application / Backend Validation (Python Flask)", "10", level=2)
    add_toc_item(doc, "4.2.1 Credential Length & Strength Rules", "10", level=3)
    add_toc_item(doc, "4.2.2 Duplicate Record & Identity Conflict Detection", "10", level=3)
    add_toc_item(doc, "4.2.3 Server-Side Role Enforcement & Field Stripping", "11", level=3)
    add_toc_item(doc, "4.2.4 Parameterized Query Binding (Anti-SQL Injection)", "11", level=3)
    add_toc_item(doc, "4.2.5 Query Console Exception Handling & Safe Trapping", "11", level=3)
    add_toc_item(doc, "4.3 Database / Engine-Level Integrity Constraints", "11", level=2)
    add_toc_item(doc, "4.3.1 Primary Key & Uniqueness Constraints", "11", level=3)
    add_toc_item(doc, "4.3.2 Foreign Key Referential Integrity & Cascading", "11", level=3)
    add_toc_item(doc, "4.3.3 Mandatory Not Null Checks & Attribute Boundaries", "11", level=3)
    add_toc_item(doc, "4.3.4 Automatic Timestamping & Default Values", "11", level=3)

    # 5. ER Diagram
    add_toc_item(doc, "5. ER Diagram", "12", level=1)
    add_toc_item(doc, "5.1 Visual ER Diagram Representation", "12", level=2)
    add_toc_item(doc, "5.2 Entity Breakdown & Domain Responsibilities", "12", level=2)
    add_toc_item(doc, "5.2.1 ROLES Entity", "12", level=3)
    add_toc_item(doc, "5.2.2 USERS Entity", "12", level=3)
    add_toc_item(doc, "5.2.3 LOGIN_HISTORY Entity", "12", level=3)
    add_toc_item(doc, "5.2.4 NORMALIZED_LOGS Entity", "13", level=3)
    add_toc_item(doc, "5.2.5 ALERTS Entity", "13", level=3)
    add_toc_item(doc, "5.2.6 INCIDENTS Entity", "13", level=3)
    add_toc_item(doc, "5.2.7 INCIDENT_ALERTS Entity (Junction Bridge)", "13", level=3)
    add_toc_item(doc, "5.3 Cardinalities & Structural Relationship Mappings", "13", level=2)
    add_toc_item(doc, "5.3.1 One-to-Many (1:N) Relational Connections", "13", level=3)
    add_toc_item(doc, "5.3.2 Many-to-Many (M:N) Decomposition Mechanics", "13", level=3)

    # 6. Database Schema
    add_toc_item(doc, "6. Database Schema", "14", level=1)
    add_toc_item(doc, "6.1 ROLES Table (Access Control Levels)", "14", level=2)
    add_toc_item(doc, "6.2 USERS Table (Personnel & Authentication)", "14", level=2)
    add_toc_item(doc, "6.3 LOGINHISTORY Table (Authentication Audit Trail)", "15", level=2)
    add_toc_item(doc, "6.4 NORMALIZEDLOGS Table (Central Event Repository)", "15", level=2)
    add_toc_item(doc, "6.5 ALERTS Table (Security Threats)", "16", level=2)
    add_toc_item(doc, "6.6 INCIDENTS Table (Master Security Cases)", "16", level=2)
    add_toc_item(doc, "6.7 INCIDENTALERTS Table (Associative Junction Table)", "17", level=2)
    add_toc_item(doc, "6.8 Summary of Foreign Key Dependencies", "17", level=2)

    # 7. Implementation Details
    add_toc_item(doc, "7. Implementation Details (with Screenshots of Webpages)", "18", level=1)
    add_toc_item(doc, "7.1 Technological Stack & System Environment", "18", level=2)
    add_toc_item(doc, "7.2 Public Landing Page (Figure 7.1)", "18", level=2)
    add_toc_item(doc, "7.3 User Authentication & Login Screen (Figure 7.2)", "19", level=2)
    add_toc_item(doc, "7.4 Security Operations Center Dashboard (Figure 7.3)", "20", level=2)
    add_toc_item(doc, "7.5 Centralized Log Management Interface (Figure 7.4)", "21", level=2)
    add_toc_item(doc, "7.6 Threat Alerts Management Interface (Figure 7.5)", "22", level=2)
    add_toc_item(doc, "7.7 Security Incidents Management Interface (Figure 7.6)", "23", level=2)
    add_toc_item(doc, "7.8 Interactive SQL Query Editor (Figure 7.7)", "24", level=2)
    add_toc_item(doc, "7.9 System Settings & Theme Customization (Figure 7.8)", "25", level=2)

    # 8. Conclusion
    add_toc_item(doc, "8. Conclusion", "26", level=1)
    add_toc_item(doc, "8.1 Project Summary", "26", level=2)
    add_toc_item(doc, "8.2 Key Accomplishments & Architectural Triumphs", "26", level=2)
    add_toc_item(doc, "8.3 Personal Learning Outcomes & Academic Evaluation", "27", level=2)

    # 9. Future Enhancements
    add_toc_item(doc, "9. Future Enhancements", "28", level=1)
    add_toc_item(doc, "9.1 Machine Learning Anomaly Detection (Unsupervised AI)", "28", level=2)
    add_toc_item(doc, "9.2 Automated Real-Time Alerts Dispatch (Email & Webhook)", "28", level=2)
    add_toc_item(doc, "9.3 Distributed High-Throughput Log Ingestion (Kafka / Beats)", "29", level=2)
    add_toc_item(doc, "9.4 Multi-Factor Authentication (MFA / 2FA via TOTP)", "29", level=2)
    add_toc_item(doc, "9.5 Automated Compliance & Audit PDF Reporting", "29", level=2)

    # ==========================================
    # LIST OF FIGURES
    # ==========================================
    p_lof_header = doc.add_paragraph()
    p_lof_header.paragraph_format.space_before = Pt(18)
    p_lof_header.paragraph_format.space_after = Pt(6)
    r_lof = p_lof_header.add_run("LIST OF FIGURES")
    r_lof.font.size = Pt(13)
    r_lof.font.bold = True
    r_lof.font.color.rgb = RGBColor(0, 0, 0)

    add_toc_item(doc, "Figure 5.1: SENTINALX Entity-Relationship (ER) Diagram", "12", level=2)
    add_toc_item(doc, "Figure 7.1: SENTINALX Public Landing Screen", "18", level=2)
    add_toc_item(doc, "Figure 7.2: User Login & Registration Interface", "19", level=2)
    add_toc_item(doc, "Figure 7.3: Central Security Operations Center (SOC) Dashboard", "20", level=2)
    add_toc_item(doc, "Figure 7.4: Centralized Log Management & Search Interface", "21", level=2)
    add_toc_item(doc, "Figure 7.5: Threat Alerts Management Interface", "22", level=2)
    add_toc_item(doc, "Figure 7.6: Security Incidents Management & Case Coordination", "23", level=2)
    add_toc_item(doc, "Figure 7.7: Interactive SQL Query Editor & Database Schema Sidebar", "24", level=2)
    add_toc_item(doc, "Figure 7.8: System Settings & Dynamic Theme Switcher", "25", level=2)

    # ==========================================
    # LIST OF TABLES
    # ==========================================
    p_lot_header = doc.add_paragraph()
    p_lot_header.paragraph_format.space_before = Pt(16)
    p_lot_header.paragraph_format.space_after = Pt(6)
    r_lot = p_lot_header.add_run("LIST OF TABLES")
    r_lot.font.size = Pt(13)
    r_lot.font.bold = True
    r_lot.font.color.rgb = RGBColor(0, 0, 0)

    add_toc_item(doc, "Table 3.1: Three-Schema Architecture Component Comparison", "9", level=2)
    add_toc_item(doc, "Table 6.1: ROLES Table (Access Control Levels)", "14", level=2)
    add_toc_item(doc, "Table 6.2: USERS Table (Personnel & Authentication)", "14", level=2)
    add_toc_item(doc, "Table 6.3: LOGINHISTORY Table (Authentication Audit Trail)", "15", level=2)
    add_toc_item(doc, "Table 6.4: NORMALIZEDLOGS Table (Central Event Repository)", "15", level=2)
    add_toc_item(doc, "Table 6.5: ALERTS Table (Security Threats)", "16", level=2)
    add_toc_item(doc, "Table 6.6: INCIDENTS Table (Master Security Cases)", "16", level=2)
    add_toc_item(doc, "Table 6.7: INCIDENTALERTS Table (Junction Table for M:N Relationship)", "17", level=2)

    doc.add_page_break()

    # ==========================================
    # 1. INTRODUCTION
    # ==========================================
    add_heading_1(doc, "1. Introduction")
    
    add_heading_2(doc, "1.1 Background & Context")
    add_paragraph(doc, 
        "In modern computing environments, every computer, server, database, firewall, and web application writes a continuous digital diary of its daily activities. These records are formally known as log files. Whenever an employee logs in, opens a protected file, encounters a network error, or types the wrong password, an event log is created.")
    
    add_heading_3(doc, "1.1.1 Role of Digital Logs in Modern Computing")
    add_paragraph(doc,
        "Logs serve as the primary source of truth for understanding computer operations. They establish a timeline of events that can be audited during forensics or real-time security tracking.")

    add_heading_3(doc, "1.1.2 Limitations of Manual Log Inspection")
    add_paragraph(doc,
        "In a small workplace with only three or four computers, a system administrator could theoretically review these logs by hand. However, in modern enterprises, hundreds of connected devices produce millions of log lines every single day. A human administrator simply cannot read millions of lines of raw text to detect attacks.")

    add_heading_2(doc, "1.2 The Core Problem")
    add_heading_3(doc, "1.2.1 Log Heterogeneity & Scattered Silos")
    add_paragraph(doc, 
        "Different systems record logs in mutually incompatible formats. Linux audit records, Windows event logs, and web server access files all use different timestamp layouts, attribute labels, and field encodings, creating isolated data silos.")

    add_heading_3(doc, "1.2.2 High Volume Threat Blind Spots")
    add_paragraph(doc,
        "The sheer volume of logs produces cyber blind spots where serious security breaches often go completely unnoticed for weeks or months because anomalous activities are buried under routine chatter.")

    add_heading_2(doc, "1.3 What is SENTINALX?")
    add_heading_3(doc, "1.3.1 Definition & SIEM Paradigm")
    add_paragraph(doc, 
        "SENTINALX is an enterprise-grade Security Information and Event Management (SIEM) and centralized log management platform. It acts like a digital 24/7 security guard, combining centralized log storage with real-time threat analytics.")

    add_heading_3(doc, "1.3.2 Centralized Logging and Triage Philosophy")
    add_paragraph(doc,
        "By channeling event logs into a centralized MySQL database (sentiX), normalizing inconsistent structures into uniform relational records, automatically identifying suspicious threats, and grouping related security alerts into manageable cases, SENTINALX empowers security teams to remediate cyber threats rapidly.")

    add_heading_2(doc, "1.4 Project Purpose & Scope")
    add_heading_3(doc, "1.4.1 Primary Objectives & Expected Outcomes")
    add_paragraph(doc, 
        "The primary purpose of this project is to implement a robust, reliable, and user-friendly cybersecurity monitoring platform that puts Advanced Database Management System (ADBMS) concepts into practical action:")
    add_bullet(doc, "Centralized ingestion and structured storage of security, network, and application event logs.", bold_prefix="Central Log Collection: ")
    add_bullet(doc, "Relational modeling using normalized schemas to eliminate redundant data and ensure data consistency.", bold_prefix="Database Normalization: ")
    add_bullet(doc, "Automated alert triage with risk scoring and structured status progression (Open, Investigating, Resolved, Closed).", bold_prefix="Threat Alert Lifecycle: ")
    add_bullet(doc, "Incident coordination allowing analysts to link multiple alerts into unified high-level threat investigations.", bold_prefix="Incident Management: ")
    add_bullet(doc, "Strict Role-Based Access Control (RBAC) ensuring standard users and security analysts cannot tamper with record assignments or execute destructive commands.", bold_prefix="Access Security: ")
    add_bullet(doc, "An interactive in-browser SQL Query Editor with live database schema inspection for academic demonstrations and custom queries.", bold_prefix="Interactive Query Console: ")

    add_heading_3(doc, "1.4.2 Boundaries & Academic Context (MCA 2nd Sem ADBMS)")
    add_paragraph(doc,
        "This project is developed in fulfillment of the MCA 2nd Semester curriculum for Advanced Database Management Systems and Cybersecurity, highlighting hands-on mastery over multi-tier database architectures, indexing, referential integrity, and web integration.")

    # ==========================================
    # 2. FUNCTIONAL OVERVIEW
    # ==========================================
    add_heading_1(doc, "2. Functional Overview")
    add_paragraph(doc, 
        "The SENTINALX platform is divided into distinct, cohesive functional modules that cater to both day-to-day Security Operations Center (SOC) workflows and administrative database oversight.")

    add_heading_2(doc, "2.1 User Authentication and Role-Based Access Control (RBAC)")
    add_heading_3(doc, "2.1.1 Cryptographic Password Security (SHA-256)")
    add_paragraph(doc, 
        "Security systems must protect themselves first. SENTINALX features an authentication system that verifies user credentials using SHA-256 cryptographic password hashing. Raw passwords are never stored in plaintext.")

    add_heading_3(doc, "2.1.2 Administrator Capabilities & Privileges")
    add_paragraph(doc,
        "The Administrator possesses full control: managing user profiles, assigning security alerts and incidents to team analysts, executing raw SQL queries in the Query Console, and performing deletion operations.")

    add_heading_3(doc, "2.1.3 Security Analyst Capabilities & Operational Boundaries")
    add_paragraph(doc,
        "The Security Analyst is a focused operational user. Analysts inspect incoming logs, review threat details, and transition alert statuses (e.g., from 'Open' to 'Investigating' or 'Resolved'). Analysts cannot reassign alerts to other staff or delete audit records, preventing accidental or malicious tampering.")

    add_heading_2(doc, "2.2 Centralized Log Normalization and Monitoring")
    add_heading_3(doc, "2.2.1 Parsing & Standardizing Raw Heterogeneous Formats")
    add_paragraph(doc, 
        "Different machines record logs in wildly different styles. SENTINALX extracts the essential details from raw logs and transforms them into clean, standardized database attributes.")

    add_heading_3(doc, "2.2.2 Core Normalized Event Fields & Attributes")
    add_bullet(doc, "Exact date and time when the event occurred.", bold_prefix="Timestamp: ")
    add_bullet(doc, "Classified as Critical, High, Medium, Low, or Informational.", bold_prefix="Severity Level: ")
    add_bullet(doc, "The category of activity (e.g., Security, Authentication, Network, Application).", bold_prefix="Event Type: ")
    add_bullet(doc, "The IP address where the event originated, and the IP address of the target machine.", bold_prefix="Network Addresses: ")
    add_bullet(doc, "The transport protocol used (TCP, UDP, ICMP).", bold_prefix="Protocol: ")
    add_bullet(doc, "The outcome of the event (e.g., Allow, Deny, Login, Error, Warning).", bold_prefix="Action: ")

    add_heading_2(doc, "2.3 Threat Alerts Management")
    add_heading_3(doc, "2.3.1 Threat Detection & Scoring (0 to 100 Risk Metric)")
    add_paragraph(doc, 
        "Whenever a critical security event or suspicious behavioral anomaly is detected, an Alert record is created with an automated risk score ranging from 0.00 to 100.00.")

    add_heading_3(doc, "2.3.2 Alert Lifecycle Progression (Open, Investigating, Resolved)")
    add_paragraph(doc,
        "Each alert moves through a structured operational lifecycle: Open, Investigating, Resolved, or False Positive. Analysts inspect the full technical description in a modal window and update its lifecycle status as remediation steps are taken.")

    add_heading_2(doc, "2.4 Security Incidents Workflow")
    add_heading_3(doc, "2.4.1 Case Aggregation & Multi-Alert Linkage")
    add_paragraph(doc, 
        "In complex cyber attacks, an adversary performs multiple steps (e.g., brute-force login followed by privilege escalation). The Incidents module allows security staff to bundle multiple related alerts into a single master Incident case.")

    add_heading_3(doc, "2.4.2 Incident Investigation & Mitigation Tracking")
    add_paragraph(doc,
        "Incidents are tracked through distinct investigation phases (New, In Progress, Contained, Closed), ensuring coordinated team mitigation and clear audit accountability.")

    add_heading_2(doc, "2.5 In-Browser SQL Query Editor & Schema Viewer")
    add_heading_3(doc, "2.5.1 Direct In-Browser Query Execution Engine")
    add_paragraph(doc, 
        "Built specifically to demonstrate Advanced Database Management System (ADBMS) principles, the Query Editor gives authorized administrators direct SQL access to the underlying MySQL database right from the web browser.")

    add_heading_3(doc, "2.5.2 Dynamic Information Schema Inspection Sidebar")
    add_paragraph(doc,
        "An interactive collapsible sidebar dynamically queries MySQL's information schema to display every table name and column data type, eliminating the need to memorize table structures.")

    add_heading_2(doc, "2.6 System Settings and Dynamic SOC Themes")
    add_heading_3(doc, "2.6.1 Multi-Theme Engine (Light, SOC Dark Room, Cyber Blue)")
    add_paragraph(doc, 
        "Recognizing that security operators work in different environments, SENTINALX provides three instant visual themes: Light Mode, Dark SOC Mode, and Cyber Blue Neon Mode.")

    add_heading_3(doc, "2.6.2 Client-Side Persistence via LocalStorage")
    add_paragraph(doc,
        "Theme choices and dashboard auto-refresh settings are stored in browser local storage and persist seamlessly across logins and page reloads.")

    # ==========================================
    # 3. SYSTEM ARCHITECTURE
    # ==========================================
    add_heading_1(doc, "3. System Architecture (3 Schema Architecture)")
    add_paragraph(doc, 
        "In database design theory (ANSI/SPARC standard), the Three-Schema Architecture is a fundamental concept that separates the user's view of data from its physical storage on hardware. This separation provides Logical Data Independence and Physical Data Independence.")

    add_heading_2(doc, "3.1 Architectural Principles of 3-Schema Model")
    add_heading_3(doc, "3.1.1 ANSI/SPARC Framework Overview")
    add_paragraph(doc, 
        "The architecture divides database systems into three distinct tiers: External, Conceptual, and Internal. Each tier serves a specific audience and isolates structural modifications from cascading across the entire application stack.")

    add_heading_3(doc, "3.1.2 Concept of Data Independence in ADBMS")
    add_paragraph(doc,
        "Data independence ensures that schema definitions at lower levels can change without forcing changes at higher levels, vastly lowering maintenance overhead.")

    add_heading_2(doc, "3.2 External Level (View Schema)")
    add_heading_3(doc, "3.2.1 Security Operations Dashboard External View")
    add_paragraph(doc, 
        "Displays high-level KPI metric cards and Chart.js graphs. Users interact with synthesized visual metrics rather than low-level SQL tables.")

    add_heading_3(doc, "3.2.2 Analyst Role-Restricted View Schema")
    add_paragraph(doc,
        "Security analysts receive a restricted view where assignment dropdowns and delete buttons are removed, presenting only the fields relevant to threat triage.")

    add_heading_3(doc, "3.2.3 Administrator Database Query View Schema")
    add_paragraph(doc,
        "Provides a specialized administrative view enabling raw SQL execution, schema exploration, and user account management.")

    add_heading_3(doc, "3.2.4 Logical Data Independence Implementation")
    add_paragraph(doc,
        "If a new internal tracking attribute is added to a database table, the external web views for analysts continue functioning without any disruption or code breakage.")

    add_heading_2(doc, "3.3 Conceptual Level (Logical Schema)")
    add_heading_3(doc, "3.3.1 Entity Identification & Logical Relational Model")
    add_paragraph(doc, 
        "Defines all core entities: Users, Roles, LoginHistory, NormalizedLogs, Alerts, Incidents, and IncidentAlerts without hardware disk details.")

    add_heading_3(doc, "3.3.2 Foreign Key Mapping & Relational Constraints")
    add_paragraph(doc,
        "Enforces relational integrity: a User must have a valid Role (Foreign Key), each Alert links to a Log, and multiple Alerts link to an Incident via an associative junction table.")

    add_heading_3(doc, "3.3.3 Semantic Integrity & Normalization Standards")
    add_paragraph(doc,
        "Guarantees that usernames and emails are unique, passwords are encrypted, and database redundancy is eliminated to satisfy Third Normal Form (3NF).")

    add_heading_2(doc, "3.4 Internal Level (Physical Schema)")
    add_heading_3(doc, "3.4.1 MySQL InnoDB Storage Engine Mechanics")
    add_paragraph(doc, 
        "Governs how records, fields, and transaction logs are organized on disk using write-ahead logging (WAL) and memory buffers.")

    add_heading_3(doc, "3.4.2 B-Tree Index Allocation on Primary Identifiers")
    add_paragraph(doc,
        "B-Tree primary key indexes on user_id, log_id, alert_id, and incident_id allow instantaneous record lookups in O(log N) time, even across hundreds of thousands of logs.")

    add_heading_3(doc, "3.4.3 Data Type Selection & Storage Optimization")
    add_paragraph(doc,
        "Data types are strictly optimized: BIGINT for high-volume logs, VARCHAR with strict length boundaries, DATETIME for chronological ordering, and DECIMAL(5,2) for exact risk scoring.")

    add_heading_3(doc, "3.4.4 Physical Data Independence Implementation")
    add_paragraph(doc,
        "If we migrate the database from an HDD to an SSD, or alter MySQL B-Tree block sizes, the conceptual tables and external web views remain completely untouched.")

    add_heading_2(doc, "3.5 Three-Schema Architecture Component Comparison")
    table_arch = doc.add_table(rows=4, cols=3)
    apply_table_styles(table_arch)
    headers = ["Schema Level", "Component in SENTINALX", "Primary Benefit / Function"]
    for j, h in enumerate(headers):
        table_arch.cell(0, j).paragraphs[0].text = h

    arch_data = [
        ("External Level (View Schema)", "Web UI, Flask Jinja2 Templates, Role-based Dashboard Views", "Tailors data visibility to the user's role; provides Logical Data Independence."),
        ("Conceptual Level (Logical Schema)", "MySQL Relational Model, ER Design, Tables & Foreign Keys", "Defines all business entities, constraints, and relationships without disk details."),
        ("Internal Level (Physical Schema)", "MySQL InnoDB Storage Engine, B-Tree Indexes, Disk File System", "Manages physical block allocation, indexing, and ACID transaction logging.")
    ]
    for i, row in enumerate(arch_data):
        table_arch.cell(i+1, 0).paragraphs[0].text = row[0]
        table_arch.cell(i+1, 1).paragraphs[0].text = row[1]
        table_arch.cell(i+1, 2).paragraphs[0].text = row[2]

    # ==========================================
    # 4. DATA VALIDATION
    # ==========================================
    add_heading_1(doc, "4. Data Validation (if any)")
    add_paragraph(doc, 
        "Data validation is the practice of ensuring that data entered into the system is accurate, safe, and formatted correctly before it reaches the database. In a cybersecurity application, improper validation can lead to security vulnerabilities such as SQL Injection or data corruption.")

    add_heading_2(doc, "4.1 Frontend / Client-Side Validation")
    add_heading_3(doc, "4.1.1 Mandatory Form Field Checks")
    add_paragraph(doc, "Input elements for critical information use HTML5 'required' attributes, preventing empty submissions.")

    add_heading_3(doc, "4.1.2 Email & Pattern Format Verification")
    add_paragraph(doc, "Registration forms verify that emails conform to the standard name@domain format before dispatch.")

    add_heading_3(doc, "4.1.3 Password Consistency & Matching")
    add_paragraph(doc, "Client-side validation verifies that 'Password' and 'Confirm Password' match exactly prior to dispatch.")

    add_heading_2(doc, "4.2 Application / Backend Validation (Python Flask)")
    add_heading_3(doc, "4.2.1 Credential Length & Strength Rules")
    add_paragraph(doc, "Passwords must be at least 6 characters in length to prevent easily guessed credentials.")

    add_heading_3(doc, "4.2.2 Duplicate Record & Identity Conflict Detection")
    add_paragraph(doc, "Prior to inserting a new user, the backend queries the database to confirm that the requested username and email are not already registered.")

    add_heading_3(doc, "4.2.3 Server-Side Role Enforcement & Field Stripping")
    add_paragraph(doc, "When an alert update is received, the backend inspects session['role']. If the user is an Analyst, any submitted assigned_to value is stripped out on the server, guaranteeing that non-admins cannot bypass UI restrictions.")

    add_heading_3(doc, "4.2.4 Parameterized Query Binding (Anti-SQL Injection)")
    add_paragraph(doc, "All database queries use parameterized binding (%s placeholders in mysql.connector). Input values are never concatenated directly into SQL strings, completely neutralizing SQL Injection attacks.")

    add_heading_3(doc, "4.2.5 Query Console Exception Handling & Safe Trapping")
    add_paragraph(doc, "In the Query Editor, destructive or invalid SQL statements raise clean Python exceptions which are caught and displayed as friendly error alerts, preventing server crashes.")

    add_heading_2(doc, "4.3 Database / Engine-Level Integrity Constraints")
    add_heading_3(doc, "4.3.1 Primary Key & Uniqueness Constraints")
    add_paragraph(doc, "Every primary entity possesses a unique integer identifier (user_id, log_id, alert_id, incident_id) that cannot be null or duplicated.")

    add_heading_3(doc, "4.3.2 Foreign Key Referential Integrity & Cascading")
    add_paragraph(doc, "Foreign keys prevent orphaned records. For example, a user cannot be created with a non-existent role_id, and alerts in incidentalerts must reference existing incident and alert IDs.")

    add_heading_3(doc, "4.3.3 Mandatory Not Null Checks & Attribute Boundaries")
    add_paragraph(doc, "Crucial fields such as log timestamp, severity, and username are defined with NOT NULL constraints, preventing corrupted blank rows.")

    add_heading_3(doc, "4.3.4 Automatic Timestamping & Default Values")
    add_paragraph(doc, "Dates and processing flags automatically default to NOW() and 1 respectively, ensuring consistent tracking timestamps across all entries.")

    # ==========================================
    # 5. ER DIAGRAM
    # ==========================================
    add_heading_1(doc, "5. ER Diagram")
    add_heading_2(doc, "5.1 Visual ER Diagram Representation")
    add_paragraph(doc, 
        "The Entity-Relationship (ER) Diagram models the database entities, their constituent attributes, and the cardinalities of the relationships connecting them. Below is the relational ER model of the SENTINALX database:")

    # Embed ER Diagram image
    add_image_with_caption(doc, 'doc_assets/00_er_diagram.png', 
                           "Figure 5.1: SENTINALX Entity-Relationship (ER) Diagram (MySQL / sentiX)", width_in=6.2)

    add_heading_2(doc, "5.2 Entity Breakdown & Domain Responsibilities")
    add_heading_3(doc, "5.2.1 ROLES Entity")
    add_paragraph(doc, "Stores system access tiers (e.g., Administrator, Security Analyst, Viewer). Identified by primary key role_id.")

    add_heading_3(doc, "5.2.2 USERS Entity")
    add_paragraph(doc, "Stores security personnel profiles, including username, encrypted password_hash, contact email, and active status. Linked to ROLES via role_id.")

    add_heading_3(doc, "5.2.3 LOGIN_HISTORY Entity")
    add_paragraph(doc, "An immutable audit trail documenting login events, user IP addresses, timestamps, and login success/failure status.")

    add_heading_3(doc, "5.2.4 NORMALIZED_LOGS Entity")
    add_paragraph(doc, "The high-volume repository of standardized security events, capturing source IP, destination IP, protocol, action, and event severity.")

    add_heading_3(doc, "5.2.5 ALERTS Entity")
    add_paragraph(doc, "Contains prioritized threat notifications resulting from suspicious log behavior. Each alert stores severity, title, calculated risk score, status, and the assigned analyst.")

    add_heading_3(doc, "5.2.6 INCIDENTS Entity")
    add_paragraph(doc, "High-level security investigation cases that group multiple alerts together under a single master case.")

    add_heading_3(doc, "5.2.7 INCIDENT_ALERTS Entity (Junction Bridge)")
    add_paragraph(doc, "An associative bridge entity that implements a Many-to-Many (M:N) relationship between INCIDENTS and ALERTS.")

    add_heading_2(doc, "5.3 Cardinalities & Structural Relationship Mappings")
    add_heading_3(doc, "5.3.1 One-to-Many (1:N) Relational Connections")
    add_bullet(doc, "One role can be assigned to multiple users (ROLES -> USERS, 1:N).")
    add_bullet(doc, "One user generates multiple login history audit records over time (USERS -> LOGIN_HISTORY, 1:N).")
    add_bullet(doc, "One user can have multiple alerts assigned to their queue (USERS -> ALERTS, 1:N).")
    add_bullet(doc, "One user can manage or investigate multiple security incidents (USERS -> INCIDENTS, 1:N).")
    add_bullet(doc, "One normalized log event can trigger alerts (NORMALIZED_LOGS -> ALERTS, 1:N).")

    add_heading_3(doc, "5.3.2 Many-to-Many (M:N) Decomposition Mechanics")
    add_paragraph(doc,
        "One incident can bundle multiple alerts, and an alert can belong to multiple security investigations. This Many-to-Many relationship is decomposed using the INCIDENT_ALERTS junction table into two 1:N relationships, maintaining Third Normal Form (3NF).")

    # ==========================================
    # 6. DATABASE SCHEMA
    # ==========================================
    add_heading_1(doc, "6. Database Schema")
    add_paragraph(doc, 
        "Below are the complete, normalized relational schema definitions for all tables residing in the sentiX MySQL database. Each table is detailed with its column names, data types, key constraints, and descriptions:")

    tables_info = [
        ("6.1 ROLES Table (Access Control Levels)", [
            ("role_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique numerical identifier for each system role."),
            ("role_name", "VARCHAR(50)", "NOT NULL, UNIQUE", "Name of the role (e.g., Admin, Security Analyst, Viewer).")
        ]),
        ("6.2 USERS Table (Personnel & Authentication)", [
            ("user_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for each user account."),
            ("username", "VARCHAR(50)", "NOT NULL, UNIQUE", "Unique login username."),
            ("password_hash", "VARCHAR(255)", "NOT NULL", "Cryptographic SHA-256 hash of the user password."),
            ("email", "VARCHAR(100)", "NOT NULL, UNIQUE", "User email address for notifications and identification."),
            ("full_name", "VARCHAR(100)", "NULL", "User's full real name."),
            ("role_id", "INT", "FOREIGN KEY -> roles(role_id)", "Role assigned to this user."),
            ("is_active", "TINYINT(1)", "DEFAULT 1", "Account status flag (1 = Active, 0 = Inactive)."),
            ("created_at", "DATETIME", "DEFAULT NOW()", "Timestamp when the account was registered."),
            ("last_login", "DATETIME", "NULL", "Timestamp of the user's most recent successful login.")
        ]),
        ("6.3 LOGINHISTORY Table (Authentication Audit Trail)", [
            ("history_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique audit record identifier."),
            ("user_id", "INT", "FOREIGN KEY -> users(user_id)", "The user account attempting to log in."),
            ("login_time", "DATETIME", "DEFAULT NOW()", "Timestamp when login was attempted."),
            ("ip_address", "VARCHAR(45)", "NULL", "Client IP address from which login originated."),
            ("user_agent", "VARCHAR(255)", "NULL", "Web browser and operating system signature."),
            ("status", "VARCHAR(20)", "NULL", "Result of login attempt ('Success' or 'Failed').")
        ]),
        ("6.4 NORMALIZEDLOGS Table (Central Event Repository)", [
            ("log_id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique 64-bit log record identifier."),
            ("timestamp", "DATETIME", "NOT NULL", "Date and time the event occurred on the source device."),
            ("severity", "VARCHAR(20)", "NOT NULL", "Severity level (Critical, High, Medium, Low, Info)."),
            ("event_type", "VARCHAR(50)", "NULL", "Type of event (Security, Authentication, Network, System)."),
            ("source_ip", "VARCHAR(45)", "NULL", "IP address of the origin device/host."),
            ("dest_ip", "VARCHAR(45)", "NULL", "IP address of the target/destination device."),
            ("protocol", "VARCHAR(20)", "NULL", "Network communication protocol (TCP, UDP, ICMP)."),
            ("action", "VARCHAR(50)", "NULL", "Action taken (Allow, Deny, Login, Error, Warning)."),
            ("message", "TEXT", "NULL", "Full descriptive log message and technical payload.")
        ]),
        ("6.5 ALERTS Table (Security Threats)", [
            ("alert_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique alert identifier."),
            ("title", "VARCHAR(200)", "NOT NULL", "Brief descriptive title of the detected threat."),
            ("severity", "VARCHAR(20)", "NOT NULL", "Alert priority (Critical, High, Medium, Low)."),
            ("description", "TEXT", "NULL", "Comprehensive technical details of the suspicious activity."),
            ("status", "VARCHAR(20)", "DEFAULT 'Open'", "Current lifecycle state (Open, Investigating, Resolved, Closed)."),
            ("assigned_to", "INT", "FOREIGN KEY -> users(user_id)", "Security analyst assigned to investigate the alert."),
            ("risk_score", "DECIMAL(5,2)", "DEFAULT 50.00", "Calculated numerical threat risk score (0.00 to 100.00)."),
            ("created_at", "DATETIME", "DEFAULT NOW()", "Timestamp when the alert was triggered."),
            ("updated_at", "DATETIME", "DEFAULT NOW()", "Timestamp of the last status update."),
            ("resolved_at", "DATETIME", "NULL", "Timestamp when the threat was successfully resolved.")
        ]),
        ("6.6 INCIDENTS Table (Master Security Cases)", [
            ("incident_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique incident case identifier."),
            ("title", "VARCHAR(200)", "NOT NULL", "Title describing the overarching security incident."),
            ("description", "TEXT", "NULL", "Case notes, impact assessment, and investigation scope."),
            ("severity", "VARCHAR(20)", "NOT NULL", "Incident priority level (Low, Medium, High, Critical)."),
            ("status", "VARCHAR(20)", "DEFAULT 'New'", "Progress state (New, In Progress, Contained, Closed)."),
            ("assigned_to", "INT", "FOREIGN KEY -> users(user_id)", "Lead investigator assigned to the case."),
            ("created_by", "INT", "FOREIGN KEY -> users(user_id)", "User or administrator who opened the incident."),
            ("risk_score", "DECIMAL(5,2)", "DEFAULT 50.00", "Calculated aggregate incident risk score."),
            ("created_at", "DATETIME", "DEFAULT NOW()", "Timestamp when incident was created."),
            ("closed_at", "DATETIME", "NULL", "Timestamp when incident was fully mitigated and closed.")
        ]),
        ("6.7 INCIDENTALERTS Table (Associative Junction Table)", [
            ("incident_id", "INT", "PRIMARY KEY, FOREIGN KEY -> incidents(incident_id)", "Incident case identifier."),
            ("alert_id", "INT", "PRIMARY KEY, FOREIGN KEY -> alerts(alert_id)", "Linked alert identifier.")
        ])
    ]

    for title, rows in tables_info:
        add_heading_2(doc, title)
        tbl = doc.add_table(rows=len(rows)+1, cols=4)
        apply_table_styles(tbl)
        tbl_headers = ["Column Name", "Data Type", "Keys / Constraints", "Description"]
        for j, h in enumerate(tbl_headers):
            tbl.cell(0, j).paragraphs[0].text = h
        for i, row in enumerate(rows):
            tbl.cell(i+1, 0).paragraphs[0].text = row[0]
            tbl.cell(i+1, 1).paragraphs[0].text = row[1]
            tbl.cell(i+1, 2).paragraphs[0].text = row[2]
            tbl.cell(i+1, 3).paragraphs[0].text = row[3]

    add_heading_2(doc, "6.8 Summary of Foreign Key Dependencies")
    add_paragraph(doc, "Foreign keys guarantee relational integrity across all seven tables. The dependencies map as follows: Users reference Roles(role_id); LoginHistory references Users(user_id); Alerts reference Users(assigned_to); Incidents reference Users(assigned_to, created_by); and IncidentAlerts references both Incidents(incident_id) and Alerts(alert_id).")

    # ==========================================
    # 7. IMPLEMENTATION DETAILS
    # ==========================================
    add_heading_1(doc, "7. Implementation Details (with Screenshots of the Webpages)")
    add_paragraph(doc, 
        "This section documents the actual working implementation of the SENTINALX platform. Below are high-resolution screenshots of each web page accompanied by a detailed layman explanation of its functional purpose, UI design, and underlying database behavior:")

    add_heading_2(doc, "7.1 Technological Stack & System Environment")
    add_bullet(doc, "Windows 11 with PowerShell automation environment.", bold_prefix="Operating System: ")
    add_bullet(doc, "Python 3 with modular Flask Blueprints architecture.", bold_prefix="Backend Framework: ")
    add_bullet(doc, "MySQL 8 Community Server (Database: sentiX) with InnoDB engine.", bold_prefix="Relational Database: ")
    add_bullet(doc, "Bootstrap 5, Chart.js for data visualization, and Bootstrap Icons.", bold_prefix="Frontend UI: ")

    screenshots_info = [
        ("7.2 Public Landing Page (Figure 7.1)", "doc_assets/01_landing.png", 
         "Figure 7.1: SENTINALX Public Landing Screen",
         "The landing page serves as the professional welcome gateway to the platform. Built with a modern dark cybersecurity aesthetic, it features an impactful hero section, platform mission statement, and intuitive navigation links that guide authorized personnel to login or register. It immediately communicates the system's purpose as a Next-Gen SIEM."),
        
        ("7.3 User Authentication & Login Screen (Figure 7.2)", "doc_assets/02_login.png", 
         "Figure 7.2: User Login & Registration Interface",
         "The authentication screen allows security personnel to log into their workspace. When a user submits their username and password, the Flask backend generates a SHA-256 hash of the password using Python's hashlib and compares it against the password_hash stored in the MySQL database. Successful logins write an entry into the loginhistory table and redirect to the dashboard, while failed attempts display a clear flash warning message."),
        
        ("7.4 Security Operations Center Dashboard (Figure 7.3)", "doc_assets/03_dashboard.png", 
         "Figure 7.3: Central Security Operations Center (SOC) Dashboard",
         "The dashboard is the nerve center of the application. It displays four real-time KPI cards: Total Logs collected, Active Alerts, Total Incidents, and Registered Users. Below the KPIs, two interactive Chart.js visualizations render the log distribution by severity (Critical, High, Medium, Low, Info) and a 7-day chronological event activity timeline. Beneath the charts, real-time tables display the latest security alerts and incoming normalized logs with quick-action buttons."),
        
        ("7.5 Centralized Log Management Interface (Figure 7.4)", "doc_assets/04_logs.png", 
         "Figure 7.4: Centralized Log Management & Search Interface",
         "The Log Management interface presents the high-volume normalizedlogs table in a paginated, searchable grid. Each row displays the event timestamp, severity badge, event category, source IP, destination IP, protocol, action taken, and message. A search bar enables multi-field filtering across IP addresses and log messages. Administrators can also click 'Add Log' to manually record simulated security events."),
        
        ("7.6 Threat Alerts Management Interface (Figure 7.5)", "doc_assets/05_alerts.png", 
         "Figure 7.5: Threat Alerts Management Interface",
         "The Alerts page organizes security alerts by priority. Each row lists the Alert ID, severity level, title, risk score, status, and assigned analyst. Security analysts can click the 'View Details' eye icon to open a comprehensive inspection modal displaying the full technical narrative and timestamps. By clicking the pencil icon, analysts can update the alert status (Open, Investigating, Resolved) while assignment controls remain strictly reserved for Administrators."),
        
        ("7.7 Security Incidents Management Interface (Figure 7.6)", "doc_assets/06_incidents.png", 
         "Figure 7.6: Security Incidents Management & Case Coordination",
         "The Incidents screen allows the security team to handle major threats systematically. Incident cases summarize multiple underlying alerts. Analysts can review case descriptions, track severity and risk scores, and transition cases through states like 'In Progress', 'Contained', or 'Closed'. A modal allows administrators to create new incidents and link specific alerts simultaneously."),
        
        ("7.8 Interactive SQL Query Editor (Figure 7.7)", "doc_assets/07_query_editor.png", 
         "Figure 7.7: Interactive SQL Query Editor & Database Schema Sidebar",
         "A signature feature designed for the MCA ADBMS curriculum, the Query Editor provides a direct SQL terminal in the browser. Authorized administrators can write raw SQL queries (SELECT, GROUP BY, JOIN) and click 'Execute Query' to view a dynamically generated data table showing fetched records and column headers. On the right, an accordion-based Database Schema sidebar dynamically inspects MySQL's information schema to display every table name and column data type in real time."),
        
        ("7.9 System Settings & Theme Customization (Figure 7.8)", "doc_assets/08_settings.png", 
         "Figure 7.8: System Settings & Dynamic Theme Switcher",
         "The Settings page offers user customization and system transparency. It includes a theme selector allowing users to switch between Light Mode, Dark SOC Mode, and Cyber Blue Neon Mode with instant browser persistence. It also features dashboard auto-refresh interval settings, threat notification threshold controls, project technical specifications, and a safe logout confirmation modal.")
    ]

    for sec_title, img_path, caption, explanation in screenshots_info:
        add_heading_2(doc, sec_title)
        add_paragraph(doc, explanation)
        add_image_with_caption(doc, img_path, caption, width_in=6.0)

    # ==========================================
    # 8. CONCLUSION
    # ==========================================
    add_heading_1(doc, "8. Conclusion")
    
    add_heading_2(doc, "8.1 Project Summary")
    add_paragraph(doc, 
        "The SENTINALX SIEM project successfully addresses the critical challenge of scattered, overwhelming digital log data by providing a centralized, secure, and user-friendly monitoring platform. By combining a normalized MySQL relational database with a responsive Python Flask web application, the system bridges the gap between low-level database management and high-level cybersecurity operations.")

    add_heading_2(doc, "8.2 Key Accomplishments & Architectural Triumphs")
    add_bullet(doc, "Implementation of a 3NF normalized relational database schema in MySQL (sentiX) with full referential integrity and B-Tree indexing.", bold_prefix="Relational Modeling: ")
    add_bullet(doc, "Practical demonstration of the ANSI/SPARC 3-Schema Architecture, ensuring logical and physical data independence.", bold_prefix="Architectural Compliance: ")
    add_bullet(doc, "Strict enforcement of Role-Based Access Control (RBAC), ensuring that security analysts cannot bypass authorization to reassign cases or delete records.", bold_prefix="Access Security: ")
    add_bullet(doc, "Integration of an in-browser SQL Query Editor with live information_schema inspection, demonstrating hands-on ADBMS query execution.", bold_prefix="ADBMS Demonstration: ")
    add_bullet(doc, "Modern, ergonomic user interface supporting live Chart.js visualizations, responsive Bootstrap layouts, and persistent multi-theme SOC modes.", bold_prefix="User Experience: ")

    add_heading_2(doc, "8.3 Personal Learning Outcomes & Academic Evaluation")
    add_paragraph(doc, 
        "Ultimately, SENTINALX serves as an effective, educational, and functional security tool that fulfills all objectives of the MCA 2nd Semester ADBMS and Cybersecurity curriculum.")

    # ==========================================
    # 9. FUTURE ENHANCEMENTS
    # ==========================================
    add_heading_1(doc, "9. Future Enhancements")
    add_paragraph(doc, 
        "While SENTINALX provides a complete, working foundation for centralized logging and threat tracking, several enhancements can be introduced in future iterations to scale the system for enterprise-scale deployments:")

    add_heading_2(doc, "9.1 Machine Learning Anomaly Detection (Unsupervised AI)")
    add_paragraph(doc, "Integrating machine learning algorithms (such as Isolation Forests or K-Means clustering) to automatically establish a baseline of normal network behavior and flag zero-day anomalies without needing manual rules.")

    add_heading_2(doc, "9.2 Automated Real-Time Alerts Dispatch (Email & Webhook)")
    add_paragraph(doc, "Connecting the alert engine to SMTP email gateways and webhook endpoints (e.g., Slack, Microsoft Teams, Discord) to instantly notify on-call security staff when Critical severity alerts arise.")

    add_heading_2(doc, "9.3 Distributed High-Throughput Log Ingestion (Kafka / Beats)")
    add_paragraph(doc, "Deploying lightweight endpoint agents (such as Elastic Beats or FluentBit) and an Apache Kafka messaging queue to ingest tens of thousands of logs per second from geographically dispersed server clusters.")

    add_heading_2(doc, "9.4 Multi-Factor Authentication (MFA / 2FA via TOTP)")
    add_paragraph(doc, "Enforcing Time-based One-Time Passwords (TOTP) via authenticator apps (Google Authenticator, Authy) to provide two-factor authentication (2FA) for analyst and admin logins.")

    add_heading_2(doc, "9.5 Automated Compliance & Audit PDF Reporting")
    add_paragraph(doc, "Adding automated PDF and CSV export modules that generate formal compliance audit reports (such as ISO 27001 or PCI-DSS summary reports) with a single click.")

    # Save Document
    output_path = r"C:\Users\rajde\Desktop\2nd Sem Projects\sentinalx\SENTINALX_Project_Documentation.docx"
    try:
        doc.save(output_path)
        print(f"Document successfully created at: {output_path}")
    except PermissionError:
        alt_path = r"C:\Users\rajde\Desktop\2nd Sem Projects\sentinalx\SENTINALX_Project_Documentation_Updated.docx"
        doc.save(alt_path)
        print(f"File was open in Word. Saved updated version to: {alt_path}")

if __name__ == '__main__':
    build_document()
