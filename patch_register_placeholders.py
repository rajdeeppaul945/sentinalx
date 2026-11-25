with open("templates/register.html", "r") as f:
    content = f.read()

content = content.replace('placeholder="John Doe"', 'placeholder="Your Full Name"')
content = content.replace('placeholder="johndoe"', 'placeholder="Your Username"')
content = content.replace('placeholder="john@example.com"', 'placeholder="example@gmail.com"')

with open("templates/register.html", "w") as f:
    f.write(content)
print("Registration placeholders updated.")
