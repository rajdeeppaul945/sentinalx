with open("templates/dashboard.html", "r") as f:
    c = f.read()

old = "{% block page_title %}Dashboard{% endblock %}"
new = "{% block page_title %}Dashboard <span class='text-muted fs-5 fw-normal ms-2'>| Hello, {{ session.full_name or session.username }}</span>{% endblock %}"

c = c.replace(old, new)

with open("templates/dashboard.html", "w") as f:
    f.write(c)
print("Dashboard greeting added.")
