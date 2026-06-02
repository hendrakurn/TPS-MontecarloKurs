"""
WSGI entry point for production deployment.
Imports the Dash app and exposes its Flask server for gunicorn.
"""

from dash_app_v2 import app

# Expose the Flask server for gunicorn
server = app.server

if __name__ == '__main__':
    app.run()
