with open("templates/landing.html", "r") as f:
    content = f.read()

content = content.replace("family=Inter:wght@400;600;700;800", "family=Playfair+Display:wght@400;500;600;700;800")
content = content.replace("'Inter', sans-serif", "'Playfair Display', serif")

with open("templates/landing.html", "w") as f:
    f.write(content)
print("Landing page font changed to Playfair Display.")
