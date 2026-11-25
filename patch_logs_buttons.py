import re
with open("templates/logs.html", "r") as f:
    c = f.read()

c = re.sub(
    r'<button class="btn btn-success me-2" data-bs-toggle="modal" data-bs-target="#addLogModal">.*?</button>',
    r'{% if session.role == "Admin" %}\n\g<0>\n{% endif %}',
    c, flags=re.DOTALL
)
c = re.sub(
    r'<button class="btn btn-info me-2" data-bs-toggle="modal" data-bs-target="#uploadLogModal">.*?</button>',
    r'{% if session.role == "Admin" %}\n\g<0>\n{% endif %}',
    c, flags=re.DOTALL
)

with open("templates/logs.html", "w") as f:
    f.write(c)
