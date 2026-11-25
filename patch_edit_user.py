with open("routes/users.py", "r") as f:
    c = f.read()

import re

old_edit = """def edit_user(user_id):
    password = request.form.get('password')
    role_id = request.form.get('role_id')
    
    if password:
        hashed = hashlib.sha256(password.encode()).hexdigest()
        db.execute_non_query("UPDATE Users SET password_hash = %s, role_id = %s WHERE user_id = %s", (hashed, role_id, user_id))
    else:
        db.execute_non_query("UPDATE Users SET role_id = %s WHERE user_id = %s", (role_id, user_id))
        
    flash("User updated", "success")
    return redirect(url_for('users.users_view'))"""

new_edit = """def edit_user(user_id):
    password = request.form.get('password')
    role_id = request.form.get('role_id')
    full_name = request.form.get('full_name')
    email = request.form.get('email')
    
    if password:
        hashed = hashlib.sha256(password.encode()).hexdigest()
        db.execute_non_query("UPDATE Users SET password_hash = %s, role_id = %s, full_name = %s, email = %s WHERE user_id = %s", 
                             (hashed, role_id, full_name, email, user_id))
    else:
        db.execute_non_query("UPDATE Users SET role_id = %s, full_name = %s, email = %s WHERE user_id = %s", 
                             (role_id, full_name, email, user_id))
        
    flash("User updated", "success")
    return redirect(url_for('users.users_view'))"""

c = c.replace(old_edit, new_edit)

with open("routes/users.py", "w") as f:
    f.write(c)

print("edit_user patched")
