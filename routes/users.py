from flask import Blueprint, render_template, request, redirect, url_for, flash
import hashlib
from routes.auth import login_required
from utils.decorators import role_required
import db

users_bp = Blueprint('users', __name__)

@users_bp.route('/users')
@login_required
@role_required(['Admin'])
def users_view():
    users = db.execute_query("SELECT u.*, r.role_name FROM Users u LEFT JOIN Roles r ON u.role_id = r.role_id WHERE u.is_active = 1")
    roles = db.execute_query("SELECT * FROM Roles")
    return render_template('users.html', users=users, roles=roles)

@users_bp.route('/users/add', methods=['POST'])
@login_required
@role_required(['Admin'])
def add_user():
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
    return redirect(url_for('users.users_view'))

@users_bp.route('/users/edit/<int:user_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def edit_user(user_id):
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
    return redirect(url_for('users.users_view'))

@users_bp.route('/users/delete/<int:user_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def delete_user(user_id):
    db.execute_non_query("UPDATE Users SET is_active = 0 WHERE user_id = %s", (user_id,))
    flash("User disabled", "success")
    return redirect(url_for('users.users_view'))
