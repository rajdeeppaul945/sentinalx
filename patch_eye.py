import re

def patch_file(filepath, replacements, script):
    with open(filepath, "r") as f:
        content = f.read()
    
    for old, new in replacements:
        content = content.replace(old, new)
        
    if script and "</body>" in content:
        content = content.replace("</body>", script + "\n</body>")
        
    with open(filepath, "w") as f:
        f.write(content)

script = """
<script>
function togglePassword(inputId, btn) {
    const input = document.getElementById(inputId);
    const icon = btn.querySelector('i');
    if (input.type === 'password') {
        input.type = 'text';
        icon.classList.remove('bi-eye');
        icon.classList.add('bi-eye-slash');
    } else {
        input.type = 'password';
        icon.classList.remove('bi-eye-slash');
        icon.classList.add('bi-eye');
    }
}
</script>
"""

# Patch login.html
login_old = """<input type="password" name="password" class="form-control border-start-0" required placeholder="Enter password">"""
login_new = """<input type="password" name="password" id="loginPassword" class="form-control border-start-0" required placeholder="Enter password" style="border-right: 0;">
                                <button class="btn btn-light border bg-white" style="border-left: 0 !important;" type="button" onclick="togglePassword('loginPassword', this)">
                                    <i class="bi bi-eye text-secondary"></i>
                                </button>"""

patch_file("templates/login.html", [(login_old, login_new)], script)

# Patch register.html
reg_old1 = """<input type="password" name="password" class="form-control border-start-0" required placeholder="Create a strong password">"""
reg_new1 = """<input type="password" name="password" id="regPassword" class="form-control border-start-0" required placeholder="Create a strong password" style="border-right: 0;">
                                <button class="btn btn-light border bg-white" style="border-left: 0 !important;" type="button" onclick="togglePassword('regPassword', this)">
                                    <i class="bi bi-eye text-secondary"></i>
                                </button>"""

reg_old2 = """<input type="password" name="confirm_password" class="form-control border-start-0" required placeholder="Confirm your password">"""
reg_new2 = """<input type="password" name="confirm_password" id="regConfirmPassword" class="form-control border-start-0" required placeholder="Confirm your password" style="border-right: 0;">
                                <button class="btn btn-light border bg-white" style="border-left: 0 !important;" type="button" onclick="togglePassword('regConfirmPassword', this)">
                                    <i class="bi bi-eye text-secondary"></i>
                                </button>"""

patch_file("templates/register.html", [(reg_old1, reg_new1), (reg_old2, reg_new2)], script)

print("Password eye toggle added successfully.")
