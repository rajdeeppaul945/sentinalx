import os
import time
import threading
from app import create_app
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

os.makedirs('doc_assets', exist_ok=True)

# 1. Start Flask app in background thread
app = create_app()
server_thread = threading.Thread(target=lambda: app.run(port=5088, debug=False, use_reloader=False), daemon=True)
server_thread.start()
time.sleep(2)

# 2. Setup Selenium Chrome Headless
options = Options()
options.add_argument('--headless')
options.add_argument('--window-size=1440,900')
options.add_argument('--disable-gpu')
driver = webdriver.Chrome(options=options)

base_url = 'http://127.0.0.1:5088'

try:
    print("Capturing Landing Page...")
    driver.get(f"{base_url}/")
    time.sleep(1)
    driver.save_screenshot('doc_assets/01_landing.png')

    print("Capturing Login Page...")
    driver.get(f"{base_url}/login")
    time.sleep(1)
    driver.save_screenshot('doc_assets/02_login.png')

    print("Logging in as Admin...")
    user_input = driver.find_element(By.NAME, 'username')
    pass_input = driver.find_element(By.NAME, 'password')
    user_input.send_keys('admin')
    pass_input.send_keys('admin123')
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(2)

    print("Capturing Dashboard...")
    driver.get(f"{base_url}/dashboard")
    time.sleep(2)
    driver.save_screenshot('doc_assets/03_dashboard.png')

    print("Capturing Logs Management...")
    driver.get(f"{base_url}/logs")
    time.sleep(1)
    driver.save_screenshot('doc_assets/04_logs.png')

    print("Capturing Alerts Management...")
    driver.get(f"{base_url}/alerts")
    time.sleep(1)
    driver.save_screenshot('doc_assets/05_alerts.png')

    print("Capturing Incidents Management...")
    driver.get(f"{base_url}/incidents")
    time.sleep(1)
    driver.save_screenshot('doc_assets/06_incidents.png')

    print("Capturing Query Editor...")
    driver.get(f"{base_url}/query")
    time.sleep(1)
    # let's run a query to show results
    try:
        textarea = driver.find_element(By.NAME, 'query')
        textarea.clear()
        textarea.send_keys("SELECT log_id, timestamp, severity, event_type, source_ip, action FROM normalizedlogs LIMIT 5;")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        time.sleep(1)
    except Exception as e:
        print("Query run error:", e)
    driver.save_screenshot('doc_assets/07_query_editor.png')

    print("Capturing Settings Page...")
    driver.get(f"{base_url}/settings")
    time.sleep(1)
    driver.save_screenshot('doc_assets/08_settings.png')

    print("Screenshots captured successfully!")

finally:
    driver.quit()
