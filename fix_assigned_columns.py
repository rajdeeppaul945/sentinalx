import re

with open("templates/alerts.html", "r") as f:
    c = f.read()

# Remove the duplicate Assigned To header I added: "<th>Device</th>\n                                <th>Assigned To</th>"
c = c.replace("<th>Device</th>\n                                <th>Assigned To</th>", "<th>Device</th>")

# Remove the duplicate Assigned To cell I added
c = c.replace("<td><span class=\"text-muted\"><i class=\"bi bi-hdd me-1\"></i>{{ alert.device_hostname }}</span></td>\n                                <td><span class=\"badge bg-secondary\"><i class=\"bi bi-person me-1\"></i>{{ alert.assigned_user or 'Unassigned' }}</span></td>", 
              "<td><span class=\"text-muted\"><i class=\"bi bi-hdd me-1\"></i>{{ alert.device_hostname }}</span></td>")

# Fix the original Assigned To column to use alert.assigned_user and a badge
c = c.replace("<td>{{ alert.assigned_username or 'Unassigned' }}</td>", 
              "<td><span class=\"badge bg-secondary\"><i class=\"bi bi-person me-1\"></i>{{ alert.assigned_user or 'Unassigned' }}</span></td>")

with open("templates/alerts.html", "w") as f:
    f.write(c)


with open("templates/incidents.html", "r") as f:
    c = f.read()

# Remove the duplicate Assigned To header I added
c = c.replace("<th>Creator</th>\n                                <th>Assigned To</th>", "<th>Creator</th>")

# Remove the duplicate Assigned To cell I added
c = c.replace("<td>{{ incident.creator }}</td>\n                                <td><span class=\"badge bg-secondary\"><i class=\"bi bi-person me-1\"></i>{{ incident.assigned_user or 'Unassigned' }}</span></td>", 
              "<td>{{ incident.creator }}</td>")

# Fix the original Assigned To column to use incident.assigned_user and a badge
c = c.replace("<td>{{ incident.assigned_username or 'Unassigned' }}</td>", 
              "<td><span class=\"badge bg-secondary\"><i class=\"bi bi-person me-1\"></i>{{ incident.assigned_user or 'Unassigned' }}</span></td>")

with open("templates/incidents.html", "w") as f:
    f.write(c)

print("Table columns fixed.")
