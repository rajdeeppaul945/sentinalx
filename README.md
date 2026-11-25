# SentinalX - SIEM Log Management & Threat Monitoring System

A comprehensive web-based Security Information and Event Management (SIEM) application built with Python, Flask, and MySQL.

## Features
- **Security Dashboard:** Real-time SOC metrics, severity breakdowns, and interactive threat activity timelines powered by Chart.js.
- **Log Management:** Centralized security log ingestion, filtering, and inspection.
- **Alert & Incident Management:** Role-based security alert triage, assignment, and escalation workflows.
- **Interactive SQL Query Editor:** In-app query execution engine with pre-built query templates and live database schema viewer.
- **Authentication & Role-Based Access Control:** Role separation between Administrators and Security Analysts.
- **Report Generation:** Export and review security event summaries.

## Tech Stack
- **Backend:** Python 3, Flask, MySQL Connector
- **Database:** MySQL
- **Frontend:** HTML5, CSS3, Bootstrap 5, FontAwesome, Chart.js

## Getting Started

### 1. Prerequisites
- Python 3.10+
- MySQL Server

### 2. Clone the Repository
```bash
git clone https://github.com/rajdeeppaul945/sentinalx.git
cd sentinalx
```

### 3. Set Up Virtual Environment
```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On Linux/macOS:
source .venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables
Copy `.env.example` to `.env` and update your database credentials:
```bash
cp .env.example .env
```
Edit `.env`:
```ini
MYSQL_HOST=localhost
MYSQL_DATABASE=SX
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
SECRET_KEY=your_secret_key
```

### 6. Run the Application
```bash
python app.py
```
Open your browser and navigate to `http://127.0.0.1:5000`.
