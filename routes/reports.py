from flask import Blueprint, render_template, request
from routes.auth import login_required
import db

reports_bp = Blueprint('reports', __name__)

@reports_bp.route('/reports')
@login_required
def reports_view():
    return render_template('reports.html', report_data=None)

@reports_bp.route('/reports/generate', methods=['POST'])
@login_required
def generate_report():
    report_type = request.form.get('report_type')
    date_from = request.form.get('date_from')
    date_to = request.form.get('date_to')
    
    report_data = {
        'title': f"Report: {report_type}",
        'summary': "Generated summary data based on criteria.",
        'stats': {'alerts': 100, 'incidents': 5}
    }
    
    return render_template('reports.html', report_data=report_data, 
                           report_type=report_type, date_from=date_from, date_to=date_to)
