import re

with open("templates/landing.html", "r") as f:
    content = f.read()

# 1. Update the Navigation Links
old_nav = """                    <ul class="navbar-nav gap-4">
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

new_nav = """                    <ul class="navbar-nav gap-4">
                        <li class="nav-item">
                            <a class="nav-link" href="#what-we-do">What We Do</a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#case-studies">Case Studies</a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#about-us">About Us</a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link" href="#contact-us">Contact Us</a>
                        </li>
                    </ul>"""

content = content.replace(old_nav, new_nav)

# 2. Add the sections before <!-- Scripts -->
sections = """
    <!-- What We Do Section -->
    <section id="what-we-do" class="py-5" style="background-color: #f8fafc;">
        <div class="container py-5">
            <div class="row mb-5">
                <div class="col-lg-6 text-dark">
                    <h2 class="fw-bold mb-3" style="font-size: 2.5rem; letter-spacing: -1px;">What We Do</h2>
                    <p class="text-secondary fs-5">We provide comprehensive SIEM solutions designed to monitor, detect, and respond to threats in real-time across your entire infrastructure.</p>
                </div>
            </div>
            <div class="row g-4">
                <div class="col-md-4">
                    <div class="card h-100 border-0 shadow-sm p-4">
                        <i class="bi bi-shield-check text-primary fs-1 mb-3"></i>
                        <h4 class="fw-bold">Threat Detection</h4>
                        <p class="text-secondary">Advanced behavioral analytics and correlation rules to spot anomalies before they become breaches.</p>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card h-100 border-0 shadow-sm p-4">
                        <i class="bi bi-hdd-network text-primary fs-1 mb-3"></i>
                        <h4 class="fw-bold">Log Management</h4>
                        <p class="text-secondary">Centralized, secure, and searchable log storage from thousands of endpoints and firewalls.</p>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card h-100 border-0 shadow-sm p-4">
                        <i class="bi bi-lightning text-primary fs-1 mb-3"></i>
                        <h4 class="fw-bold">Incident Response</h4>
                        <p class="text-secondary">Automated alerts and streamlined workflows to isolate and eradicate active threats instantly.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Case Studies Section -->
    <section id="case-studies" class="py-5 bg-white">
        <div class="container py-5">
            <div class="text-center mb-5">
                <h2 class="fw-bold text-dark" style="font-size: 2.5rem; letter-spacing: -1px;">Case Studies</h2>
                <p class="text-secondary fs-5">See how SentinalX protects industry leaders.</p>
            </div>
            <div class="row g-4">
                <div class="col-lg-6">
                    <div class="card border-0 shadow-sm overflow-hidden bg-dark text-white h-100">
                        <div class="card-body p-5 d-flex flex-column justify-content-center" style="background: linear-gradient(135deg, #1e293b, #0f172a);">
                            <span class="badge bg-primary align-self-start mb-3">Finance</span>
                            <h3 class="fw-bold mb-3">Global Bank Defeats Ransomware</h3>
                            <p class="text-white-50 mb-4">How our SIEM detected a zero-day ransomware strain and isolated infected subnets within 4 seconds, saving millions in potential damages.</p>
                            <a href="#" class="text-white text-decoration-none fw-bold">Read Full Case Study <i class="bi bi-arrow-right ms-1"></i></a>
                        </div>
                    </div>
                </div>
                <div class="col-lg-6">
                    <div class="card border-0 shadow-sm overflow-hidden bg-dark text-white h-100">
                        <div class="card-body p-5 d-flex flex-column justify-content-center" style="background: linear-gradient(135deg, #0369a1, #075985);">
                            <span class="badge bg-info align-self-start mb-3 text-dark">Healthcare</span>
                            <h3 class="fw-bold mb-3">Securing Patient Records</h3>
                            <p class="text-white-50 mb-4">SentinalX correlated anomalous login times with VPN access logs to stop a massive credential stuffing attack against a healthcare provider.</p>
                            <a href="#" class="text-white text-decoration-none fw-bold">Read Full Case Study <i class="bi bi-arrow-right ms-1"></i></a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- About Us Section -->
    <section id="about-us" class="py-5" style="background-color: #f8fafc;">
        <div class="container py-5">
            <div class="row align-items-center">
                <div class="col-lg-5 mb-4 mb-lg-0">
                    <img src="https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=800&q=80" class="img-fluid rounded-3 shadow-lg" alt="Cybersecurity Team">
                </div>
                <div class="col-lg-6 offset-lg-1 text-dark">
                    <h2 class="fw-bold mb-4" style="font-size: 2.5rem; letter-spacing: -1px;">About Us</h2>
                    <p class="fs-5 text-secondary mb-4">Founded in 2020 by a team of ex-NSA analysts, SentinalX was built on the belief that enterprise-grade security shouldn't be overly complex.</p>
                    <p class="text-secondary mb-4">We are a dedicated group of engineers, researchers, and security experts committed to building the fastest and most intuitive Security Information and Event Management platform on the market.</p>
                    <ul class="list-unstyled">
                        <li class="mb-2"><i class="bi bi-check-circle-fill text-primary me-2"></i> Over 500 enterprise clients</li>
                        <li class="mb-2"><i class="bi bi-check-circle-fill text-primary me-2"></i> 24/7 Global Security Operations Center</li>
                        <li class="mb-2"><i class="bi bi-check-circle-fill text-primary me-2"></i> Award-winning threat research team</li>
                    </ul>
                </div>
            </div>
        </div>
    </section>

    <!-- Contact Us Section -->
    <section id="contact-us" class="py-5 bg-white border-bottom">
        <div class="container py-5">
            <div class="row justify-content-center">
                <div class="col-lg-8 text-center text-dark">
                    <h2 class="fw-bold mb-3" style="font-size: 2.5rem; letter-spacing: -1px;">Contact Us</h2>
                    <p class="text-secondary fs-5 mb-5">Ready to secure your infrastructure? Get in touch with our security experts for a custom evaluation.</p>
                </div>
            </div>
            <div class="row justify-content-center">
                <div class="col-lg-8">
                    <div class="card border-0 shadow-lg p-5">
                        <form>
                            <div class="row g-3">
                                <div class="col-md-6">
                                    <label class="form-label text-secondary fw-medium small">First Name</label>
                                    <input type="text" class="form-control" placeholder="John">
                                </div>
                                <div class="col-md-6">
                                    <label class="form-label text-secondary fw-medium small">Last Name</label>
                                    <input type="text" class="form-control" placeholder="Doe">
                                </div>
                                <div class="col-12">
                                    <label class="form-label text-secondary fw-medium small">Work Email</label>
                                    <input type="email" class="form-control" placeholder="john@company.com">
                                </div>
                                <div class="col-12">
                                    <label class="form-label text-secondary fw-medium small">How can we help?</label>
                                    <textarea class="form-control" rows="4" placeholder="Tell us about your security needs..."></textarea>
                                </div>
                                <div class="col-12 mt-4 text-center">
                                    <button type="button" class="btn btn-primary btn-lg px-5 fw-bold">Send Message</button>
                                </div>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""

content = content.replace("    <!-- Scripts -->", sections + "\n    <!-- Scripts -->")

# Enable smooth scrolling on the page
if "html {" not in content:
    content = content.replace("        body, html {", "        html {\n            scroll-behavior: smooth;\n        }\n        body, html {")
else:
    # Just insert it into the style tag
    content = content.replace("<style>", "<style>\n        html { scroll-behavior: smooth; }")


with open("templates/landing.html", "w") as f:
    f.write(content)

print("Landing page patched with sections and smooth scrolling.")
