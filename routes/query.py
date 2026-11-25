from flask import Blueprint, render_template, request, flash, session, redirect
from db import execute_query, execute_non_query

query_bp = Blueprint('query', __name__)

@query_bp.route('/query', methods=['GET', 'POST'])
def query_editor():
    if 'user_id' not in session or session.get('role') != 'Admin':
        flash('Unauthorized access', 'danger')
        return redirect('/dashboard')

    # Fetch database schema
    schema_query = """
        SELECT TABLE_NAME, COLUMN_NAME, DATA_TYPE 
        FROM information_schema.COLUMNS 
        WHERE TABLE_SCHEMA = DATABASE()
        ORDER BY TABLE_NAME, ORDINAL_POSITION;
    """
    schema_results = execute_query(schema_query)
    schema_info = {}
    if schema_results:
        for row in schema_results:
            t_name = row['TABLE_NAME']
            if t_name not in schema_info:
                schema_info[t_name] = []
            schema_info[t_name].append({
                'column': row['COLUMN_NAME'],
                'type': row['DATA_TYPE']
            })

    query = ""
    results = None
    columns = []
    error = None

    if request.method == 'POST':
        query = request.form.get('query', '').strip()
        if query:
            try:
                if query.upper().startswith(('SELECT', 'SHOW', 'DESCRIBE')):
                    results = execute_query(query)
                    if results and len(results) > 0:
                        columns = list(results[0].keys())
                else:
                    # Allow updates, inserts, deletes for Admin
                    rows_affected = execute_non_query(query)
                    flash(f'Query executed successfully. {rows_affected} row(s) affected.', 'success')
            except Exception as e:
                error = str(e)

    return render_template('query.html', query=query, results=results, columns=columns, error=error, schema_info=schema_info)
