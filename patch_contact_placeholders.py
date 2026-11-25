with open("templates/landing.html", "r") as f:
    content = f.read()

content = content.replace('placeholder="John"', 'placeholder="Your First Name"')
content = content.replace('placeholder="Doe"', 'placeholder="Your Last Name"')
content = content.replace('placeholder="john@company.com"', 'placeholder="example@gmail.com"')

with open("templates/landing.html", "w") as f:
    f.write(content)
print("Placeholders updated.")
