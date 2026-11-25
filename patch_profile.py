import re

with open("routes/auth.py", "r") as f:
    auth_content = f.read()

route_code = """
import hashlib

@auth_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    user_id = session.get('user_id')
    user = db.execute_query("SELECT u.*, r.role_name FROM Users u JOIN Roles r ON u.role_id = r.role_id WHERE u.user_id = %s", (user_id,))
    
    if not user:
        flash("User not found.", "danger")
        return redirect(url_for('dashboard.dashboard_view'))
        
    user_data = user[0]
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'update_profile':
            full_name = request.form.get('full_name')
            email = request.form.get('email')
            db.execute_non_query("UPDATE Users SET full_name = %s, email = %s WHERE user_id = %s", (full_name, email, user_id))
            session['full_name'] = full_name
            flash("Profile updated successfully.", "success")
            return redirect(url_for('auth.profile'))
            
        elif action == 'change_password':
            current_password = request.form.get('current_password')
            new_password = request.form.get('new_password')
            confirm_password = request.form.get('confirm_password')
            
            curr_hash = hashlib.sha256(current_password.encode()).hexdigest()
            if curr_hash != user_data['password_hash']:
                flash("Current password is incorrect.", "danger")
                return redirect(url_for('auth.profile'))
                
            if new_password != confirm_password:
                flash("New passwords do not match.", "danger")
                return redirect(url_for('auth.profile'))
                
            new_hash = hashlib.sha256(new_password.encode()).hexdigest()
            db.execute_non_query("UPDATE Users SET password_hash = %s WHERE user_id = %s", (new_hash, user_id))
            flash("Password changed successfully.", "success")
            return redirect(url_for('auth.profile'))
            
    return render_template('profile.html', user=user_data)
"""

if "def profile()" not in auth_content:
    auth_content += "\n" + route_code
    with open("routes/auth.py", "w") as f:
        f.write(auth_content)
    print("Added profile route to auth.py")
