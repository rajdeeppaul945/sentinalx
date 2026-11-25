from flask import Blueprint, render_template, request, redirect, url_for, flash
from routes.auth import login_required
from utils.decorators import role_required
import db

rules_bp = Blueprint('rules', __name__)

@rules_bp.route('/rules')
@login_required
def rules_view():
    detection_rules = db.execute_query("""
        SELECT r.*, t.tactic_name, tech.technique_name 
        FROM DetectionRules r 
        LEFT JOIN MitreTactics t ON r.mitre_tactic_id = t.tactic_id
        LEFT JOIN MitreTechniques tech ON r.mitre_technique_id = tech.technique_id
    """)
    correlation_rules = db.execute_query("SELECT * FROM CorrelationRules")
    tactics = db.execute_query("SELECT * FROM MitreTactics")
    techniques = db.execute_query("SELECT * FROM MitreTechniques")
    
    return render_template('rules.html', detection_rules=detection_rules, 
                           correlation_rules=correlation_rules, 
                           tactics=tactics, techniques=techniques)

@rules_bp.route('/rules/detection/add', methods=['POST'])
@login_required
@role_required(['Admin'])
def add_rule():
    name = request.form.get('rule_name')
    severity = request.form.get('severity')
    description = request.form.get('description')
    mitre_tactic = request.form.get('mitre_tactic')
    mitre_technique = request.form.get('mitre_technique')
    logic = request.form.get('rule_logic')
    
    mitre_tactic = int(mitre_tactic) if mitre_tactic else None
    mitre_technique = int(mitre_technique) if mitre_technique else None
    
    sql = "INSERT INTO DetectionRules (rule_name, severity, description, mitre_tactic_id, mitre_technique_id, rule_logic, created_at, updated_at) VALUES (%s, %s, %s, %s, %s, %s, NOW(), NOW())"
    db.execute_non_query(sql, (name, severity, description, mitre_tactic, mitre_technique, logic))
    flash("Rule added", "success")
    return redirect(url_for('rules.rules_view'))

@rules_bp.route('/rules/edit/<int:rule_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def edit_rule(rule_id):
    name = request.form.get('rule_name')
    db.execute_non_query("UPDATE DetectionRules SET rule_name = %s, updated_at = NOW() WHERE rule_id = %s", (name, rule_id))
    flash("Rule updated", "success")
    return redirect(url_for('rules.rules_view'))

@rules_bp.route('/rules/delete/<int:rule_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def delete_rule(rule_id):
    db.execute_non_query("UPDATE DetectionRules SET is_active = 0, updated_at = NOW() WHERE rule_id = %s", (rule_id,))
    flash("Rule disabled", "success")
    return redirect(url_for('rules.rules_view'))

@rules_bp.route('/rules/toggle/<int:rule_id>', methods=['POST'])
@login_required
@role_required(['Admin'])
def toggle_rule(rule_id):
    db.execute_non_query("UPDATE DetectionRules SET is_active = 1 - is_active WHERE rule_id = %s", (rule_id,))
    flash("Rule toggled", "success")
    return redirect(url_for('rules.rules_view'))

@rules_bp.route('/rules/correlation/add', methods=['POST'])
@login_required
@role_required(['Admin'])
def add_correlation_rule():
    name = request.form.get('rule_name')
    description = request.form.get('description')
    time_window = request.form.get('time_window_seconds', 300)
    min_events = request.form.get('min_events', 5)
    severity = request.form.get('severity')
    pattern = request.form.get('event_pattern')
    
    sql = "INSERT INTO CorrelationRules (rule_name, description, time_window_seconds, min_events, severity, event_pattern, created_at) VALUES (%s, %s, %s, %s, %s, %s, NOW())"
    db.execute_non_query(sql, (name, description, time_window, min_events, severity, pattern))
    flash("Correlation rule added", "success")
    return redirect(url_for('rules.rules_view'))
