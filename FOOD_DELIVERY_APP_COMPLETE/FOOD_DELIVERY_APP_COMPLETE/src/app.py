import os
from flask import Flask, session
from datetime import timedelta

# Import blueprints
from home_routes import home_bp
from auth_routes import auth_bp
from menu_routes import menu_bp
from cart_routes import cart_bp
from checkout_routes import checkout_bp
from order_history_routes import order_history_bp

def create_app():
    """Create and configure Flask application"""
    
    # Ensure Flask finds the project-level `templates/` and `static/` folders
    templates_path = os.path.join(os.path.dirname(__file__), '..', 'templates')
    static_path = os.path.join(os.path.dirname(__file__), '..', 'static')
    app = Flask(__name__, template_folder=templates_path, static_folder=static_path)
    
    # Configuration
    app.config['SECRET_KEY'] = 'your_secret_key_here'  # Change this in production
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SECURE'] = False  # Set to True in production with HTTPS
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)
    
    # Register blueprints
    app.register_blueprint(home_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(menu_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(checkout_bp)
    app.register_blueprint(order_history_bp)
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='localhost', port=5000)
