with open("templates/dashboard.html", "r") as f:
    c = f.read()

c = c.replace("{{ severity_chart.labels | tojson }}", "{{ severity_chart.labels | tojson | safe }}")
c = c.replace("{{ severity_chart.data | tojson }}", "{{ severity_chart.data | tojson | safe }}")
c = c.replace("{{ timeline_chart.labels | tojson }}", "{{ timeline_chart.labels | tojson | safe }}")
c = c.replace("{{ timeline_chart.data | tojson }}", "{{ timeline_chart.data | tojson | safe }}")

with open("templates/dashboard.html", "w") as f:
    f.write(c)

print("Added safe filter to JS.")
