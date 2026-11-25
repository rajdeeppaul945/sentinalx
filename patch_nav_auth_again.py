import re

with open("templates/landing.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace New ? with Login, and Sign In with Sign Up
old_nav_html = """                        <a href="/register" class="text-white text-decoration-none opacity-75 hover-opacity-100">New ?</a>
                        <span class="mx-2 text-white-50">/</span>
                        <a href="/login" class="text-white text-decoration-none hover-opacity-100">Sign In</a>"""

new_nav_html = """                        <a href="/login" class="text-white text-decoration-none hover-opacity-100">Login</a>
                        <span class="mx-2 text-white-50">/</span>
                        <a href="/register" class="text-white text-decoration-none opacity-75 hover-opacity-100">Sign Up</a>"""

content = content.replace(old_nav_html, new_nav_html)

with open("templates/landing.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Updated to Login / Sign Up.")
