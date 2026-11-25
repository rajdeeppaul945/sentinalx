import re

with open("templates/landing.html", "r") as f:
    c = f.read()

old_nav = """                    <ul class="navbar-nav gap-2">
                        <li class="nav-item">
                            <a class="nav-link" href="#">Services <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#">Solutions <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#">Industries <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#">Portfolio <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#">Company <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
                        </li>
                    </ul>"""

new_nav = """                    <ul class="navbar-nav gap-4">
                        <li class="nav-item">
                            <a class="nav-link" href="#">What We Do <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#">Case Studies <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#">About Us</a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#">Contact Us</a>
                        </li>
                    </ul>"""

c = c.replace(old_nav, new_nav)

with open("templates/landing.html", "w") as f:
    f.write(c)
print("Landing page nav patched.")
