import re

with open("templates/landing.html", "r") as f:
    content = f.read()

# 1. Replace the fake language link with a real Bootstrap dropdown
old_lang = '<a href="#" class="text-white text-decoration-none" style="font-size: 0.85rem; font-weight: 600;">EN <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>'
new_lang = """
<div class="dropdown">
    <a href="#" class="text-white text-decoration-none" data-bs-toggle="dropdown" style="font-size: 0.85rem; font-weight: 600;" id="currentLang">EN <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
    <ul class="dropdown-menu dropdown-menu-end shadow-sm" style="min-width: 120px;">
        <li><a class="dropdown-item" href="#" onclick="setLanguage('en')">🇺🇸 English</a></li>
        <li><a class="dropdown-item" href="#" onclick="setLanguage('es')">🇪🇸 Español</a></li>
        <li><a class="dropdown-item" href="#" onclick="setLanguage('fr')">🇫🇷 Français</a></li>
    </ul>
</div>
"""
content = content.replace(old_lang, new_lang)

# 2. Add the Translation Script
js_script = """
    <!-- Translation Script -->
    <script>
        const translations = {
            'en': {
                'nav_what': 'What We Do',
                'nav_case': 'Case Studies',
                'nav_about': 'About Us',
                'nav_contact': 'Contact Us',
                'nav_login': 'LOGIN',
                'hero_title': 'SENTINALX SIEM PLATFORM',
                'hero_sub': 'Avoid costly security blind spots and monitor your infrastructure effectively with centralized intelligence.',
                'btn_start': 'GET STARTED',
                'btn_dash': 'VIEW DASHBOARD',
                'lang_label': 'EN'
            },
            'es': {
                'nav_what': 'Qué Hacemos',
                'nav_case': 'Casos de Éxito',
                'nav_about': 'Sobre Nosotros',
                'nav_contact': 'Contáctenos',
                'nav_login': 'INICIAR SESIÓN',
                'hero_title': 'PLATAFORMA SIEM SENTINALX',
                'hero_sub': 'Evite costosos puntos ciegos de seguridad y monitoree su infraestructura de manera efectiva con inteligencia centralizada.',
                'btn_start': 'EMPEZAR',
                'btn_dash': 'VER PANEL',
                'lang_label': 'ES'
            },
            'fr': {
                'nav_what': 'Ce Que Nous Faisons',
                'nav_case': 'Études de Cas',
                'nav_about': 'À Propos',
                'nav_contact': 'Contactez-Nous',
                'nav_login': 'CONNEXION',
                'hero_title': 'PLATEFORME SIEM SENTINALX',
                'hero_sub': 'Évitez les angles morts de sécurité coûteux et surveillez efficacement votre infrastructure avec une intelligence centralisée.',
                'btn_start': 'COMMENCER',
                'btn_dash': 'VOIR LE TABLEAU',
                'lang_label': 'FR'
            }
        };

        function setLanguage(lang) {
            const t = translations[lang];
            
            // Update Navbar
            document.querySelector('a[href="#what-we-do"]').innerText = t.nav_what;
            document.querySelector('a[href="#case-studies"]').innerText = t.nav_case;
            document.querySelector('a[href="#about-us"]').innerText = t.nav_about;
            document.querySelector('a[href="#contact-us"]').innerText = t.nav_contact;
            document.querySelector('a[href="/login"]').innerText = t.nav_login;
            
            // Update Hero
            document.querySelector('.hero-title').innerText = t.hero_title;
            document.querySelector('.hero-subtitle').innerText = t.hero_sub;
            document.querySelector('.btn-estimate').innerText = t.btn_start;
            document.querySelector('.btn-advisory').innerText = t.btn_dash;
            
            // Update Dropdown Label
            document.getElementById('currentLang').innerHTML = t.lang_label + ' <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i>';
            
            // Save preference
            localStorage.setItem('sentinalx_lang', lang);
        }

        // Load saved language on page load
        document.addEventListener('DOMContentLoaded', () => {
            const saved = localStorage.getItem('sentinalx_lang');
            if (saved && translations[saved]) {
                setLanguage(saved);
            }
        });
    </script>
"""

content = content.replace("</body>", js_script + "\n</body>")

with open("templates/landing.html", "w") as f:
    f.write(content)
print("Language translation injected.")
