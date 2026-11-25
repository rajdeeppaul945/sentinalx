import re

with open("templates/landing.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Replace the navbar right section
old_nav_right = """                <div class="d-none d-lg-flex align-items-center gap-4">
                    <a href="#" class="text-white text-decoration-none"><i class="bi bi-search"></i></a>
                    
<div class="dropdown">
    <a href="#" class="text-white text-decoration-none" data-bs-toggle="dropdown" style="font-size: 0.85rem; font-weight: 600;" id="currentLang">EN <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
    <ul class="dropdown-menu dropdown-menu-end shadow-sm" style="min-width: 120px;">
        <li><a class="dropdown-item" href="#" onclick="setLanguage('en')">English</a></li>
        <li><a class="dropdown-item" href="#" onclick="setLanguage('es')">EspaAol</a></li>
        <li><a class="dropdown-item" href="#" onclick="setLanguage('fr')">FranA ais</a></li>
    </ul>
</div>

                    <a href="/login" class="btn btn-nav-contact text-decoration-none" style="border-radius: 50px;">LOGIN</a>
                </div>"""

# Fallback pattern if spacing is slightly different
pattern_nav = re.compile(r'<div class="d-none d-lg-flex align-items-center gap-4">.*?</div>\s*</div>\s*</nav>', re.DOTALL)

new_nav_right = """                <div class="d-none d-lg-flex align-items-center gap-4">
                    <a href="#" class="text-white text-decoration-none"><i class="bi bi-search"></i></a>
                    <div class="text-white" style="font-size: 0.95rem; font-weight: 600; letter-spacing: 0.5px;">
                        <a href="/register" class="text-white text-decoration-none opacity-75 hover-opacity-100">New ?</a>
                        <span class="mx-2 text-white-50">/</span>
                        <a href="/login" class="text-white text-decoration-none hover-opacity-100">Sign In</a>
                    </div>
                </div>
            </div>
        </nav>"""

content = re.sub(pattern_nav, new_nav_right, content)

# 2. Remove the translation script
pattern_script = re.compile(r'<!-- Translation Script -->.*?</script>', re.DOTALL)
content = re.sub(pattern_script, '', content)

with open("templates/landing.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Removed EN tab and added New ? / Sign In.")
