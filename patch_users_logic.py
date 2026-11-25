with open("routes/users.py", "r") as f:
    c = f.read()

import re

# Patch add_user
old_add = """def add_user():
    username = request.form.get('username')
    password = request.form.get('password')
    role_id = request.form.get('role_id')
    
    hashed = hashlib.sha256(password.encode()).hexdigest()
    
    db.execute_non_query("INSERT INTO Users (username, password_hash, role_id) VALUES (%s, %s, %s)", (username, hashed, role_id))
    flash("User added", "success")
    return redirect(url_for('users.users_view'))"""

new_add = """def add_user():
    username = request.form.get('username')
    password = request.form.get('password')
    role_id = request.form.get('role_id')
    full_name = request.form.get('full_name')
    email = request.form.get('email')
    
    hashed = hashlib.sha256(password.encode()).hexdigest()
    
    existing = db.execute_query("SELECT user_id, is_active FROM Users WHERE username = %s", (username,))
    if existing:
        if existing[0]['is_active'] == 1:
            flash("Username already exists", "danger")
            return redirect(url_for('users.users_view'))
        else:
            db.execute_non_query(
                "UPDATE Users SET is_active = 1, password_hash = %s, role_id = %s, full_name = %s, email = %s WHERE user_id = %s",
                (hashed, role_id, full_name, email, existing[0]['user_id'])
            )
            flash("Reactivated previously deleted user account", "success")
            return redirect(url_for('users.users_view'))

    db.execute_non_query(
        "INSERT INTO Users (username, password_hash, role_id, full_name, email) VALUES (%s, %s, %s, %s, %s)", 
        (username, hashed, role_id, full_name, email)
    )
    flash("User added", "success")
    return redirect(url_for('users.users_view'))"""

c = c.replace(old_add, new_add)

with open("routes/users.py", "w") as f:
    f.write(c)

print("users.py patched")
