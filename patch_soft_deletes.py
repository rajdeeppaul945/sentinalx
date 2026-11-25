import re

with open("routes/users.py", "r") as f:
    c = f.read()
c = c.replace("SELECT u.*, r.role_name FROM Users u LEFT JOIN Roles r ON u.role_id = r.role_id",
              "SELECT u.*, r.role_name FROM Users u LEFT JOIN Roles r ON u.role_id = r.role_id WHERE u.is_active = 1")
with open("routes/users.py", "w") as f:
    f.write(c)

with open("routes/devices.py", "r") as f:
    c = f.read()
c = c.replace("SELECT * FROM Devices ORDER BY created_at DESC",
              "SELECT * FROM Devices WHERE status != 'Inactive' ORDER BY created_at DESC")
with open("routes/devices.py", "w") as f:
    f.write(c)

with open("routes/rules.py", "r") as f:
    c = f.read()
c = re.sub(
    r"FROM DetectionRules r\s+LEFT JOIN Users u ON r\.created_by = u\.user_id\s+LEFT JOIN MitreTactics t ON r\.mitre_tactic_id = t\.tactic_id\s+LEFT JOIN MitreTechniques tech ON r\.mitre_technique_id = tech\.technique_id\s+ORDER BY r\.created_at DESC",
    r"FROM DetectionRules r LEFT JOIN Users u ON r.created_by = u.user_id LEFT JOIN MitreTactics t ON r.mitre_tactic_id = t.tactic_id LEFT JOIN MitreTechniques tech ON r.mitre_technique_id = tech.technique_id WHERE r.is_active = 1 ORDER BY r.created_at DESC",
    c
)
with open("routes/rules.py", "w") as f:
    f.write(c)

print("Soft deletes filtered from views.")
