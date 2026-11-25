new_landing = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SENTINALX | Next-Gen SIEM</title>
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Bootstrap Icons -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.2/font/bootstrap-icons.min.css">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        body, html {
            height: 100%;
            margin: 0;
            font-family: 'Inter', sans-serif;
            background-color: #0d1117;
        }
        
        .hero-bg {
            position: relative;
            min-height: 100vh;
            background: linear-gradient(to right, rgba(15, 23, 42, 0.9) 0%, rgba(15, 23, 42, 0.7) 40%, rgba(15, 23, 42, 0.2) 100%), 
                        url('https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?auto=format&fit=crop&q=80&w=2000') no-repeat center center;
            background-size: cover;
            display: flex;
            flex-direction: column;
        }

        /* Navbar Overrides */
        .navbar-custom {
            background-color: transparent !important;
            padding: 20px 0;
        }
        .navbar-custom .nav-link {
            color: #e2e8f0 !important;
            font-size: 0.85rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            padding: 0.5rem 1rem;
        }
        .navbar-custom .nav-link:hover {
            color: #ffffff !important;
        }
        .navbar-brand {
            color: #ffffff !important;
            font-weight: 700;
            font-size: 1.5rem;
            letter-spacing: -0.5px;
        }
        .btn-nav-contact {
            background-color: #2563eb;
            color: white;
            font-weight: 600;
            font-size: 0.85rem;
            text-transform: uppercase;
            border-radius: 4px;
            padding: 8px 24px;
            border: none;
        }
        .btn-nav-contact:hover {
            background-color: #1d4ed8;
            color: white;
        }

        /* Hero Content */
        .hero-content {
            flex-grow: 1;
            display: flex;
            align-items: center;
            padding-bottom: 10vh;
        }
        .hero-title {
            color: #ffffff;
            font-size: 4.5rem;
            font-weight: 800;
            line-height: 1.1;
            margin-bottom: 1.5rem;
            text-transform: uppercase;
            letter-spacing: -1px;
        }
        .hero-subtitle {
            color: #cbd5e1;
            font-size: 1.25rem;
            line-height: 1.6;
            margin-bottom: 2.5rem;
            max-width: 90%;
        }
        
        .btn-estimate {
            background-color: #ffffff;
            color: #0f172a;
            font-weight: 700;
            text-transform: uppercase;
            padding: 14px 32px;
            border-radius: 6px;
            border: none;
            font-size: 0.95rem;
        }
        .btn-estimate:hover {
            background-color: #f8fafc;
            color: #0f172a;
        }
        
        .btn-advisory {
            background-color: #2563eb;
            color: #ffffff;
            font-weight: 700;
            text-transform: uppercase;
            padding: 14px 32px;
            border-radius: 6px;
            border: none;
            font-size: 0.95rem;
        }
        .btn-advisory:hover {
            background-color: #1d4ed8;
            color: #ffffff;
        }

        /* Trust Badges */
        .trust-badges {
            margin-top: 5rem;
            display: flex;
            gap: 2rem;
            align-items: center;
        }
        .badge-circle {
            width: 70px;
            height: 70px;
            border: 2px solid rgba(255,255,255,0.3);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: rgba(255,255,255,0.7);
            font-size: 1.5rem;
        }
        .badge-text {
            color: rgba(255,255,255,0.7);
            font-weight: 700;
            font-size: 1.1rem;
            line-height: 1;
        }
        .badge-sub {
            color: rgba(255,255,255,0.5);
            font-size: 0.65rem;
            text-transform: uppercase;
            display: block;
        }
    </style>
</head>
<body>

    <div class="hero-bg">
        <!-- Navbar -->
        <nav class="navbar navbar-expand-lg navbar-custom">
            <div class="container-fluid px-5">
                <a class="navbar-brand d-flex align-items-center gap-2" href="/">
                    <i class="bi bi-shield-lock-fill text-primary"></i> SentinalX
                </a>
                
                <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                    <i class="bi bi-list text-white fs-2"></i>
                </button>
                
                <div class="collapse navbar-collapse justify-content-center" id="navbarNav">
                    <ul class="navbar-nav gap-2">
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
                    </ul>
                </div>
                
                <div class="d-none d-lg-flex align-items-center gap-4">
                    <a href="#" class="text-white text-decoration-none"><i class="bi bi-search"></i></a>
                    <a href="#" class="text-white text-decoration-none" style="font-size: 0.85rem; font-weight: 600;">EN <i class="bi bi-chevron-down ms-1" style="font-size: 0.6rem;"></i></a>
                    <a href="/login" class="btn btn-nav-contact text-decoration-none">LOGIN</a>
                </div>
            </div>
        </nav>

        <!-- Hero Content -->
        <div class="hero-content">
            <div class="container-fluid px-5">
                <div class="row">
                    <div class="col-12 col-xl-6 col-lg-8">
                        <h1 class="hero-title">SENTINALX SIEM PLATFORM</h1>
                        <p class="hero-subtitle">Avoid costly security blind spots and monitor your infrastructure effectively with centralized intelligence.</p>
                        
                        <div class="d-flex flex-wrap gap-3">
                            <a href="/register" class="btn btn-estimate text-decoration-none">GET STARTED</a>
                            <a href="/login" class="btn btn-advisory text-decoration-none">VIEW DASHBOARD</a>
                        </div>
                        
                        <div class="trust-badges">
                            <div class="d-flex align-items-center gap-2">
                                <div class="badge-text border-end pe-2 me-1 border-secondary">
                                    SAP<br><span class="badge-sub text-warning">Gold Partner</span>
                                </div>
                            </div>
                            <div class="badge-circle">
                                <i class="bi bi-check-circle-fill text-secondary"></i>
                            </div>
                            <div class="badge-circle">
                                <i class="bi bi-shield-shaded text-secondary"></i>
                            </div>
                            <div class="badge-circle border-0 text-center">
                                <div class="badge-text" style="font-size: 0.8rem;">
                                    <i class="bi bi-star-fill text-secondary mb-1"></i><br>
                                    <span class="badge-sub">AWARDS</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Scripts -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>"""

with open("templates/landing.html", "w") as f:
    f.write(new_landing)
print("Landing page rewritten successfully.")
