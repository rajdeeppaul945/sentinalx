import re

def patch_auth_layout(filepath, img_url):
    with open(filepath, "r") as f:
        content = f.read()

    # The layout is inside <div class="container fade-in">
    # currently it looks like:
    # <div class="container fade-in">
    #     <div class="row justify-content-center">
    #         <div class="col-12 col-md-8 col-lg-5" style="max-width: 420px;">
    
    # We want to change the row and add the col-lg-6 before the card column
    
    old_row_start = '<div class="row justify-content-center">'
    new_row_start = f"""<div class="row justify-content-center align-items-center" style="min-height: 85vh;">
            <div class="col-lg-6 d-none d-lg-block text-center pe-5">
                <img src="{img_url}" class="img-fluid" style="max-width: 90%; mix-blend-mode: multiply; filter: contrast(1.1);" alt="Illustration">
            </div>"""
    
    if old_row_start in content:
        content = content.replace(old_row_start, new_row_start)
    else:
        print(f"Could not find old_row_start in {filepath}")
        
    with open(filepath, "w") as f:
        f.write(content)
    print(f"Patched {filepath}")

patch_auth_layout("templates/login.html", "https://img.freepik.com/free-vector/computer-login-concept-illustration_114360-7962.jpg")
patch_auth_layout("templates/register.html", "https://img.freepik.com/free-vector/sign-up-concept-illustration_114360-7885.jpg")
