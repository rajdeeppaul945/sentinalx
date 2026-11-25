with open("templates/landing.html", "r") as f:
    content = f.read()

footer = """
    <!-- Footer -->
    <footer class="py-5 text-center text-white" style="background-color: #0f172a; border-top: 1px solid rgba(255,255,255,0.1);">
        <div class="container">
            <div class="d-flex justify-content-center align-items-center gap-2 mb-3">
                <i class="bi bi-shield-lock-fill text-primary fs-4"></i>
                <span class="fs-5 fw-bold">SentinalX</span>
            </div>
            <ul class="list-inline mb-4 text-white-50 small">
                <li class="list-inline-item mx-3"><a href="#" class="text-white-50 text-decoration-none hover-white">Privacy Policy</a></li>
                <li class="list-inline-item mx-3"><a href="#" class="text-white-50 text-decoration-none hover-white">Terms of Service</a></li>
                <li class="list-inline-item mx-3"><a href="#" class="text-white-50 text-decoration-none hover-white">Security</a></li>
            </ul>
            <p class="mb-0 text-white-50 small">&copy; 2026 SentinalX SIEM Platform. All rights reserved.</p>
        </div>
    </footer>
"""

content = content.replace("    <!-- Scripts -->", footer + "\n    <!-- Scripts -->")

with open("templates/landing.html", "w") as f:
    f.write(content)
print("Footer added.")
