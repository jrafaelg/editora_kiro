"""
Flask application factory for Book Organizer.
"""
from flask import Flask
from flask_wtf.csrf import CSRFProtect
import os
import logging

# Initialize extensions
csrf = CSRFProtect()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_app(config_name=None):
    """Create and configure Flask application."""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['DATABASE_URL'] = os.environ.get('DATABASE_URL', 'sqlite:///book_organizer.db')
    
    if config_name == 'testing':
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        app.config['DATABASE_URL'] = 'sqlite:///:memory:'  # Use in-memory DB for testing
    
    # Initialize extensions with app
    csrf.init_app(app)
    
    # Initialize database
    try:
        from app.database import init_database
        init_database(app)
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise
    
    # Register blueprints
    from app.routes import main
    app.register_blueprint(main)
    
    return app