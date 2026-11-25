with open("templates/register.html", "r") as f:
    content = f.read()

content = content.replace('placeholder="Your Full Name"', 'placeholder="your name"')
content = content.replace('placeholder="Your Username"', 'placeholder="username"')
# example@gmail.com is already set from the previous patch, but I'll ensure it's exact

with open("templates/register.html", "w") as f:
    f.write(content)
print("Registration placeholders updated to exact strings.")
