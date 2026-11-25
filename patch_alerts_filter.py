with open("routes/alerts.py", "r") as f:
    c = f.read()

c = c.replace("status_filter = request.args.get('status', '')", "status_filter = request.args.get('status_filter', '')")
c = c.replace("severity_filter = request.args.get('severity', '')", "severity_filter = request.args.get('severity_filter', '')")

with open("routes/alerts.py", "w") as f:
    f.write(c)

print("Alerts filter patched")
