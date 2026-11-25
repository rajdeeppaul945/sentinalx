import hashlib
from flask import Blueprint, request, session, redirect, url_for, flash, render_template
from functools import wraps
import db

auth_bp = Blueprint('auth', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/')
def landing():
    """Public landing page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))
    return render_template('landing.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        hashed = hashlib.sha256(password.encode()).hexdigest()
        
        user = db.execute_query("SELECT * FROM Users WHERE username = %s AND password_hash = %s AND is_active = 1", (username, hashed))
        
        if user:
            u = user[0]
            session['user_id'] = u['user_id']
            session['username'] = u['username']
            session['role_id'] = u['role_id']
            session['full_name'] = u['full_name']
            
            # Get role name for display
            role = db.execute_query("SELECT role_name FROM Roles WHERE role_id = %s", (u['role_id'],))
            session['role'] = role[0]['role_name'] if role else 'Unknown'
            
            db.execute_non_query("INSERT INTO LoginHistory (user_id, status) VALUES (%s, 'Success')", (u['user_id'],))
            db.execute_non_query("UPDATE Users SET last_login = NOW() WHERE user_id = %s", (u['user_id'],))
            return redirect(url_for('dashboard.index'))
        else:
            db.execute_non_query("INSERT INTO LoginHistory (user_id, status) SELECT user_id, 'Failed' FROM Users WHERE username = %s", (username,))
            flash("Invalid username or password.", "danger")
            return redirect(url_for('auth.login'))
            
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        full_name = request.form.get('full_name', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validation
        if not username or not email or not full_name or not password:
            flash("All fields are required.", "danger")
            return redirect(url_for('auth.register'))
        
        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return redirect(url_for('auth.register'))
        
        if len(password) < 6:
            flash("Password must be at least 6 characters.", "danger")
            return redirect(url_for('auth.register'))
        
        # Check if username or email already exists
        existing = db.execute_query("SELECT user_id FROM Users WHERE username = %s OR email = %s", (username, email))
        if existing:
            flash("Username or email already exists.", "danger")
            return redirect(url_for('auth.register'))
        
        # Create user with Analyst role (role_id=2)
        hashed = hashlib.sha256(password.encode()).hexdigest()
        try:
            db.execute_non_query(
                "INSERT INTO Users (username, password_hash, email, full_name, role_id) VALUES (%s, %s, %s, %s, 2)",
                (username, hashed, email, full_name)
            )
            flash("Account created successfully! Please login.", "success")
            return redirect(url_for('auth.login'))
        except Exception as e:
            flash("Registration failed. Please try again.", "danger")
            return redirect(url_for('auth.register'))
    
    return render_template('register.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))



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

@auth_bp.route('/settings')
@login_required
def settings():
    user_id = session.get('user_id')
    user = db.execute_query("SELECT u.*, r.role_name FROM Users u JOIN Roles r ON u.role_id = r.role_id WHERE u.user_id = %s", (user_id,))
    user_data = user[0] if user else {}
    return render_template('settings.html', user=user_data)
