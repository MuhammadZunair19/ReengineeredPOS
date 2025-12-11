"""
Presentation Layer (MVC - Controllers)

This layer handles all user interaction and presentation concerns.
Implements the MVC pattern where:
- Controllers: API and Web route handlers (this package)
- Views: HTML templates (in templates/ directory)
- Models: Data models (in data/ package)

Components:
- api_controllers.py: REST API endpoints (Controller for API)
- web_controllers.py: Web UI routes (Controller for Web)
"""

from .api_controllers import bp as api_bp
from .web_controllers import frontend_bp

__all__ = ["api_bp", "frontend_bp"]


