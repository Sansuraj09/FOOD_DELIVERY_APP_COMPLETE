"""
Food Delivery Application - Flask Main Application
Converted from Java JSP/Servlet application to Python/Flask

This is the main entry point for the Flask application.
All routes are registered here via blueprints.
"""

from flask import Flask, session
from datetime import timedelta
import os

# ==================== APP INITIALIZATION ====================
def create_app():
    """Create and configure Flask application"""
    
    app = Flask(__name__, template_folder='templates')
    
    # ==================== CONFIGURATION ====================
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your_secret_key_here')
    
    # Session Configuration
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SECURE'] = False  # Set to True for HTTPS in production
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)
    app.config['SESSION_REFRESH_EACH_REQUEST'] = True
    
    # Upload Configuration (if needed for images)
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
    
    # ==================== REGISTER BLUEPRINTS ====================
    # Import route blueprints
    from routes_with_templates import (
        home_bp, auth_bp, menu_bp, cart_bp, 
        checkout_bp, order_history_bp
    )
    
    # Register blueprints with URL prefixes
    app.register_blueprint(home_bp, url_prefix='/')
    app.register_blueprint(auth_bp, url_prefix='/')
    app.register_blueprint(menu_bp, url_prefix='/')
    app.register_blueprint(cart_bp, url_prefix='/')
    app.register_blueprint(checkout_bp, url_prefix='/')
    app.register_blueprint(order_history_bp, url_prefix='/')
    
    # ==================== ERROR HANDLERS ====================
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors"""
        return '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Page Not Found</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    background: linear-gradient(135deg, #fc8019, #f5a623);
                    margin: 0;
                    color: white;
                }
                .container {
                    text-align: center;
                }
                h1 { font-size: 72px; margin: 0; }
                p { font-size: 24px; margin: 10px 0; }
                a {
                    display: inline-block;
                    margin-top: 20px;
                    padding: 10px 20px;
                    background: white;
                    color: #fc8019;
                    text-decoration: none;
                    border-radius: 5px;
                    font-weight: bold;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>404</h1>
                <p>Page Not Found</p>
                <a href="/">Go to Home</a>
            </div>
        </body>
        </html>
        ''', 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors"""
        return '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Server Error</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    background: linear-gradient(135deg, #c0392b, #e74c3c);
                    margin: 0;
                    color: white;
                }
                .container {
                    text-align: center;
                }
                h1 { font-size: 72px; margin: 0; }
                p { font-size: 24px; margin: 10px 0; }
                a {
                    display: inline-block;
                    margin-top: 20px;
                    padding: 10px 20px;
                    background: white;
                    color: #c0392b;
                    text-decoration: none;
                    border-radius: 5px;
                    font-weight: bold;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>500</h1>
                <p>Internal Server Error</p>
                <a href="/">Go to Home</a>
            </div>
        </body>
        </html>
        ''', 500
    
    # ==================== CONTEXT PROCESSORS ====================
    @app.context_processor
    def inject_user():
        """Make user available to all templates"""
        return {
            'logged_in_user': session.get('loggedInUser')
        }
    
    return app


# ==================== APPLICATION ENTRY POINT ====================
if __name__ == '__main__':
    app = create_app()
    
    # Development server configuration
    app.run(
        host='localhost',
        port=5000,
        debug=True,  # Set to False in production
        use_reloader=True,
        use_debugger=True
    )
