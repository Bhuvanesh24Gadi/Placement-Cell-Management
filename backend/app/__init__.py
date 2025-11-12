from flask import Flask
from flask_cors import CORS
from .config import Config

def create_app():
    """
    Application factory function: Initializes Flask app, configuration, 
    extensions (CORS), and registers all Blueprints (routes).
    """
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize CORS: Allows the frontend (localhost:3000) to communicate with the backend.
    CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}}) 

    # --- Register Blueprints (Routes) ---
    from .blueprints.auth import auth_bp
    from .blueprints.student import student_bp
    from .blueprints.tpo import tpo_bp
    from .blueprints.hod import hod_bp
    
    # Assigning specific prefixes for cleaner URL structure
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(student_bp, url_prefix='/api/student')
    app.register_blueprint(tpo_bp, url_prefix='/api/tpo')
    app.register_blueprint(hod_bp, url_prefix='/api/hod')

    # Basic root route for health check
    @app.route('/', methods=['GET'])
    def index():
        return {"message": "Placement Portal Backend is running!"}

    return app