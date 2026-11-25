from flask import render_template, request
from routes import investigation_bp
from utils.database import fetch_all
from utils.decorators import login_required

@investigation_bp.route('/', methods=['GET'])
@login_required
def index():
    query_str = request.args.get('q', '')
    results = []
    
    if query_str:
        # Search in logs
        search_query = f"%{query_str}%"
        sql = """
            SELECT l.*, d.device_name 
            FROM logs l
            LEFT JOIN devices d ON l.device_id = d.device_id
            WHERE l.source_ip LIKE %s 
               OR l.username LIKE %s 
               OR l.event_type LIKE %s
               OR d.device_name LIKE %s
            ORDER BY l.timestamp DESC
            LIMIT 100 OFFSET 0
        """
        results = fetch_all(sql, (search_query, search_query, search_query, search_query))
        
    return render_template('investigation.html', results=results, query=query_str)
