from flask import Blueprint, render_template
from routes.auth import login_required
from services import mitre_mapper

mitre_bp = Blueprint('mitre', __name__)

@mitre_bp.route('/mitre')
@login_required
def mitre_view():
    tactics = mitre_mapper.get_attack_matrix()
    alert_counts = mitre_mapper.get_tactic_alert_counts()
    technique_alert_counts = mitre_mapper.get_technique_alert_counts()
    
    return render_template('mitre.html', tactics=tactics, 
                           alert_counts=alert_counts, 
                           technique_alert_counts=technique_alert_counts)
