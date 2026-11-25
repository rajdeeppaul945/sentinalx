with open("templates/landing.html", "r") as f:
    content = f.read()

old_url = "https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?auto=format&fit=crop&q=80&w=2000"
new_url = "https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&q=80&w=2000"

content = content.replace(old_url, new_url)

with open("templates/landing.html", "w") as f:
    f.write(content)
print("Hero image updated.")
