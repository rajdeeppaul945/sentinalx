import re

with open("templates/landing.html", "r") as f:
    content = f.read()

# 1. Add "Trusted By" banner after hero-bg
trusted_banner = """
    <!-- Trusted By Section -->
    <section class="py-4 bg-white border-bottom shadow-sm position-relative" style="z-index: 10;">
        <div class="container">
            <div class="row align-items-center justify-content-center opacity-50 text-center g-4">
                <div class="col-6 col-md-2"><h5 class="fw-bold mb-0 text-secondary">TechCorp</h5></div>
                <div class="col-6 col-md-2"><h5 class="fw-bold mb-0 text-secondary">GlobalNet</h5></div>
                <div class="col-6 col-md-2"><h5 class="fw-bold mb-0 text-secondary">FinSecure</h5></div>
                <div class="col-6 col-md-2"><h5 class="fw-bold mb-0 text-secondary">HealthPlus</h5></div>
                <div class="col-6 col-md-2"><h5 class="fw-bold mb-0 text-secondary">CloudSync</h5></div>
            </div>
        </div>
    </section>
"""
content = content.replace('</div>\n\n    <!-- What We Do Section -->', '</div>\n' + trusted_banner + '\n    <!-- What We Do Section -->')

# 2. Add Testimonials before About Us
testimonials = """
    <!-- Testimonials Section -->
    <section class="py-5" style="background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);">
        <div class="container py-5">
            <div class="text-center mb-5">
                <h2 class="fw-bold text-white" style="font-size: 2.5rem; letter-spacing: -1px;">What Security Leaders Say</h2>
                <p class="text-white-50 fs-5">Don't just take our word for it.</p>
            </div>
            <div class="row g-4">
                <div class="col-md-4">
                    <div class="card h-100 bg-white border-0 shadow p-4" style="border-radius: 12px;">
                        <div class="d-flex text-warning mb-3">
                            <i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i>
                        </div>
                        <p class="fs-5 fst-italic text-dark mb-4">"SentinalX reduced our incident response time from hours to literally minutes. It is the backbone of our SOC."</p>
                        <div class="mt-auto d-flex align-items-center gap-3">
                            <div class="bg-primary text-white rounded-circle d-flex align-items-center justify-content-center fw-bold" style="width: 45px; height: 45px;">SJ</div>
                            <div>
                                <h6 class="fw-bold mb-0 text-dark">Sarah Jenkins</h6>
                                <span class="text-secondary small">CISO, GlobalNet</span>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card h-100 bg-white border-0 shadow p-4" style="border-radius: 12px;">
                        <div class="d-flex text-warning mb-3">
                            <i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i>
                        </div>
                        <p class="fs-5 fst-italic text-dark mb-4">"The MITRE ATT&CK mapping feature alone is worth the investment. We finally have clear visibility into adversary tactics."</p>
                        <div class="mt-auto d-flex align-items-center gap-3">
                            <div class="bg-success text-white rounded-circle d-flex align-items-center justify-content-center fw-bold" style="width: 45px; height: 45px;">MR</div>
                            <div>
                                <h6 class="fw-bold mb-0 text-dark">Marcus Reed</h6>
                                <span class="text-secondary small">Head of SecOps, FinSecure</span>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card h-100 bg-white border-0 shadow p-4" style="border-radius: 12px;">
                        <div class="d-flex text-warning mb-3">
                            <i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i>
                        </div>
                        <p class="fs-5 fst-italic text-dark mb-4">"Deploying SentinalX was incredibly fast. The pre-built correlation rules caught a targeted attack on day one."</p>
                        <div class="mt-auto d-flex align-items-center gap-3">
                            <div class="bg-info text-white rounded-circle d-flex align-items-center justify-content-center fw-bold" style="width: 45px; height: 45px;">EL</div>
                            <div>
                                <h6 class="fw-bold mb-0 text-dark">Elena Lopez</h6>
                                <span class="text-secondary small">VP Infrastructure, CloudSync</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""
content = content.replace('    <!-- About Us Section -->', testimonials + '\n    <!-- About Us Section -->')

# 3. Add Platform Stats before Contact Us
stats = """
    <!-- Stats Section -->
    <section class="py-5 bg-white border-top border-bottom">
        <div class="container py-4">
            <div class="row text-center g-4">
                <div class="col-md-3">
                    <h2 class="fw-bold text-primary display-4 mb-2">10B+</h2>
                    <p class="text-secondary fw-bold text-uppercase tracking-wide mb-0">Logs Analyzed Daily</p>
                </div>
                <div class="col-md-3">
                    <h2 class="fw-bold text-primary display-4 mb-2">99.9%</h2>
                    <p class="text-secondary fw-bold text-uppercase tracking-wide mb-0">Platform Uptime</p>
                </div>
                <div class="col-md-3">
                    <h2 class="fw-bold text-primary display-4 mb-2">250+</h2>
                    <p class="text-secondary fw-bold text-uppercase tracking-wide mb-0">Pre-built Rules</p>
                </div>
                <div class="col-md-3">
                    <h2 class="fw-bold text-primary display-4 mb-2"><i class="bi bi-infinity"></i></h2>
                    <p class="text-secondary fw-bold text-uppercase tracking-wide mb-0">Scalability</p>
                </div>
            </div>
        </div>
    </section>
"""
content = content.replace('    <!-- Contact Us Section -->', stats + '\n    <!-- Contact Us Section -->')

with open("templates/landing.html", "w") as f:
    f.write(content)
print("Added elements to landing page.")
