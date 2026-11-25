with open("routes/dashboard.py", "r") as f:
    c = f.read()

c = c.replace("'total_devices': db.execute_scalar(\"SELECT COUNT(*) FROM Devices\") or 0,", 
              "'total_devices': db.execute_scalar(\"SELECT COUNT(*) FROM Devices WHERE status != 'Inactive'\") or 0,")
c = c.replace("'total_users': db.execute_scalar(\"SELECT COUNT(*) FROM Users\") or 0,", 
              "'total_users': db.execute_scalar(\"SELECT COUNT(*) FROM Users WHERE is_active = 1\") or 0,")

with open("routes/dashboard.py", "w") as f:
    f.write(c)

print("Dashboard stats patched.")
