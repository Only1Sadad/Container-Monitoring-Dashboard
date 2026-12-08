"""
This module initializes the Flask application for the Container Monitoring Dashboard.
creates flask application using application factory pattern. It sets up the application instance and registers blueprints for routing.

"""

from flask import Flask # type: ignore

def create_app():

    """
    Create and configure the Flask application.
    """

    app = Flask(__name__)

    # Register blueprints and routes here 
    # from .routes import main 
    
    from app.routes import main
    app.register_blueprint(main)

    return app