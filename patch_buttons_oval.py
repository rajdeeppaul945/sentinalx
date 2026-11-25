with open("templates/landing.html", "r") as f:
    content = f.read()

content = content.replace("border-radius: 6px;", "border-radius: 50px;")
content = content.replace("border-radius: 4px;", "border-radius: 50px;")

# We also need to fix the Send Message button in the contact form
content = content.replace('class="btn btn-primary btn-lg px-5 fw-bold"', 'class="btn btn-primary btn-lg px-5 fw-bold rounded-pill"')

with open("templates/landing.html", "w") as f:
    f.write(content)
print("Buttons changed to oval.")
