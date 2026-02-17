from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
# Import blueprints (to be created)
# from routes.auth_routes import auth_bp
# from routes.video_routes import video_bp
# from routes.alert_routes import alert_bp
# from routes.analytics_routes import analytics_bp

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    CORS(app)
    
    # Initialize extensions (DB, JWT, etc.)
    from db.models import db
    db.init_app(app)
    
    # Register Blueprints
    from routes.auth_routes import auth_bp
    from routes.video_routes import video_bp
    from routes.alert_routes import alert_bp
    from routes.analytics_routes import analytics_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(video_bp, url_prefix='/api/video')
    app.register_blueprint(alert_bp, url_prefix='/api/alerts')
    app.register_blueprint(analytics_bp, url_prefix='/api/analytics')
    
    @app.route('/')
    def health_check():
        return jsonify({"status": "healthy", "service": "DeepVision Backend"})

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
