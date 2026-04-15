"""
Error Handlers - Phase 7
Custom branded error handlers for the Event Planner and Approval System.
Objective 1: Comprehensive Error Handling Framework.
Prevents stack trace leakage in production while logging internally with context.
"""
import traceback
from flask import render_template, request, current_app
from flask_wtf.csrf import CSRFError
from sqlalchemy.exc import SQLAlchemyError, DBAPIError

def register_error_handlers(app):
    """
    Registers custom error handlers for the Flask application.
    All errors show branded templates with no internal details exposed.
    """

    @app.errorhandler(CSRFError)
    def handle_csrf_error(e):
        """Handle CSRF token expiration/invalid — show friendly refresh page."""
        app.logger.warning(
            f"CSRF Security Event: Invalid/Expired token on {request.path} from {request.remote_addr}. Description: {e.description}"
        )
        # Using 400.html as generic bad request if specific csrf template not available, 
        # but Phase 6 had errors/csrf_error.html.
        return render_template('errors/csrf_error.html', reason=e.description), 400

    @app.errorhandler(400)
    def bad_request_error(error):
        """Handle malformed requests."""
        app.logger.info(f"400 Bad Request: {request.path}")
        return render_template('errors/400.html'), 400

    @app.errorhandler(403)
    def forbidden_error(error):
        """
        Handle unauthorized access attempts.
        Objective 2: Log Security Events.
        """
        app.logger.warning(
            f"SECURITY EVENT: Unauthorized access attempt (403 Forbidden) on {request.path} by {request.remote_addr}"
        )
        return render_template('errors/403.html'), 403

    @app.errorhandler(404)
    def not_found_error(error):
        """Handle pages not found."""
        app.logger.info(f"404 Not Found: {request.path}")
        return render_template('errors/404.html'), 404

    @app.errorhandler(429)
    def ratelimit_error(error):
        """
        Handle rate limit exceeded (Flask-Limiter).
        Returns a user-friendly page, NOT raw JSON.
        """
        app.logger.warning(
            f"SECURITY EVENT: Rate limit exceeded on {request.path} by {request.remote_addr}"
        )
        return render_template('errors/429.html'), 429

    @app.errorhandler(500)
    def internal_error(error):
        """
        Handle internal server errors.
        Objective 1: Graceful Degradation & Traceback Hiding.
        Logs the full stack trace internally but shows a generic message to the user.
        """
        app.logger.error(
            f"500 Internal Server Error on {request.method} {request.path}:\n"
            f"{traceback.format_exc()}"
        )
        return render_template('errors/500.html'), 500

    @app.errorhandler(SQLAlchemyError)
    @app.errorhandler(DBAPIError)
    def handle_db_error(error):
        """
        Objective 1: Handle database connection failures or transaction errors.
        Prevents raw DB error leakage.
        """
        app.logger.critical(
            f"CRITICAL DATABASE ERROR: {str(error)}\n"
            f"Traceback: {traceback.format_exc()}"
        )
        # In production, we don't want to leak "Database Error" specifically if we can avoid it,
        # but 500.html message already covers "Service Temporarily Unavailable" sentiment.
        return render_template('errors/500.html', db_error=True), 500

    @app.errorhandler(405)
    def method_not_allowed_error(error):
        """Handle incorrect HTTP methods."""
        return render_template('errors/400.html'), 405
