import re

def patch_file(filepath):
    with open(filepath, "r") as f:
        content = f.read()
    
    if "bi-house-door-fill" not in content:
        content = re.sub(r'(<body[^>]*>)', r'\1\n    <a href="/" class="btn btn-dark position-absolute top-0 start-0 m-3 shadow-sm" style="z-index: 10; border-radius: 8px;">\n        <i class="bi bi-house-door-fill me-2"></i>Back to Home\n    </a>', content, count=1)
        
        with open(filepath, "w") as f:
            f.write(content)
            print(f"Patched {filepath}")

patch_file("templates/login.html")
patch_file("templates/register.html")
