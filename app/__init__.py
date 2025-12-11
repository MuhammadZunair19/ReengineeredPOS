"""
Flask Application Factory

This module creates and configures the Flask application instance.
Implements the Factory pattern for application creation.

Architecture:
- Presentation Layer: presentation/ (Controllers - MVC)
- Business Logic Layer: business/ (Services)
- Data Access Layer: data/ (Models, Repository)
"""

from flask import Flask
from pathlib import Path

from .data import init_db_command, db
from .presentation import api_bp, frontend_bp


def create_app():
    """
    Application Factory Pattern
    
    Creates and configures the Flask application with proper layering:
    - Presentation Layer: API and Web controllers
    - Business Logic Layer: Services
    - Data Access Layer: Models and database
    """
    # Get the parent directory (ReengineeredPOS) for templates and static files
    app_dir = Path(__file__).parent
    project_root = app_dir.parent
    
    app = Flask(
        __name__,
        template_folder=str(project_root / "templates"),
        static_folder=str(project_root / "static"),
        static_url_path="/static"
    )

    # Basic configuration – SQLite by default
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pos.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "dev-secret-key-change-in-production-pos-system-2024"  # Required for sessions

    # Initialize Data Access Layer
    db.init_app(app)

    # CLI command to initialize DB schema
    app.cli.add_command(init_db_command)

    # Register Presentation Layer blueprints (Controllers)
    app.register_blueprint(api_bp, url_prefix="/api")
    app.register_blueprint(frontend_bp)

    return app


