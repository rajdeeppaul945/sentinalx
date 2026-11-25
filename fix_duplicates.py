import re
import os

files = ['users.html', 'devices.html', 'rules.html', 'alerts.html', 'incidents.html']

for file in files:
    path = os.path.join("templates", file)
    with open(path, "r") as f:
        content = f.read()
    
    # Remove all injected modals.
    cleaned = re.sub(r'<!-- Edit .*?</script>\n', '', content, flags=re.DOTALL)
    
    with open(path, "w") as f:
        f.write(cleaned)

print("Duplicates removed.")
