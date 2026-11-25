import os

for file in ['users.html', 'devices.html', 'rules.html', 'alerts.html', 'incidents.html', 'logs.html', 'dashboard.html']:
    path = os.path.join("templates", file)
    if not os.path.exists(path): continue
    
    with open(path, "r") as f:
        content = f.read()
    
    # Replace literal \ followed by ' with just '
    content = content.replace("\\'", "'")
    
    with open(path, "w") as f:
        f.write(content)

print("Slashes fixed.")
