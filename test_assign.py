import sys
sys.path.append('.')
import db

# Force assign alert 1 to user 1
db.execute_non_query("UPDATE Alerts SET assigned_to = 1")
print("All alerts assigned to user 1")
