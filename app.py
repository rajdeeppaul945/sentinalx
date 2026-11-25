from flask import Flask, session, redirect
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.logs import logs_bp
    from routes.alerts import alerts_bp
    from routes.incidents import incidents_bp
    from routes.users import users_bp
    from routes.reports import reports_bp
    from routes.api import api_bp
    from routes.query import query_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(logs_bp)
    app.register_blueprint(alerts_bp)
    app.register_blueprint(incidents_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(query_bp)

    @app.route('/devices')
    @app.route('/rules')
    @app.route('/mitre')
    def disabled_modules():
        return redirect('/dashboard')

    @app.context_processor
    def inject_user():
        return dict(session=session)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
