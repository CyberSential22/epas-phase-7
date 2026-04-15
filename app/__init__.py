"""
Application Factory - Phase 6
Initializes Flask app, extensions, security middleware, and custom filters.
"""
import os
from flask import Flask, session, request
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from flask_login import LoginManager
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from app.config import config
from app.utils.logger import setup_logger

db = SQLAlchemy()
csrf = CSRFProtect()
login_manager = LoginManager()
limiter = Limiter(key_func=get_remote_address, default_limits=["200 per day", "50 per hour"])
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'


def create_app(config_name: str = None) -> Flask:
    """
    Application Factory Pattern.
    Initializes Flask app, extensions, security, and logging.
    """
    if config_name is None:
        config_name = os.environ.get('FLASK_CONFIG', 'default')

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # ── Trust Proxy Configuration (Phase 7) ─────────────────────────
    # If enabled, configure Flask to trust X-Forwarded-For from reverse proxies (Vercel/Render)
    if app.config.get('ENABLE_PROXY_FIX'):
        from werkzeug.middleware.proxy_fix import ProxyFix
        app.wsgi_app = ProxyFix(
            app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1
        )

    # Initialize extensions
    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)
    limiter.init_app(app)

    # Setup Logging
    setup_logger(app)

    with app.app_context():
        # ── Database Initialization (Phase 7) ──────────────────────
        # Auto-create tables on first run (useful for Supabase/Render)
        db.create_all()

        from app.models.user import User
        from app.models.department import Department  # Phase 8: Dynamic departments

        @login_manager.user_loader
        def load_user(user_id):
            user = User.query.get(int(user_id))
            # Check if user is active; deactivated users should not be loadable
            if user and not user.is_active:
                return None
            return user

        # ── Register Blueprints ─────────────────────────────────────
        from app.blueprints.main import main_bp
        from app.blueprints.events import events_bp
        from app.blueprints.auth import auth_bp
        from app.blueprints.faculty import faculty_bp
        from app.blueprints.dept_head import dept_head_bp
        from app.blueprints.admin import admin_bp
        from app.blueprints.approvals import approvals_bp
        from app.blueprints.user import user_bp

        app.register_blueprint(main_bp)
        app.register_blueprint(events_bp, url_prefix='/events')
        app.register_blueprint(auth_bp, url_prefix='/auth')
        app.register_blueprint(faculty_bp, url_prefix='/faculty')
        app.register_blueprint(dept_head_bp, url_prefix='/depthead')
        app.register_blueprint(admin_bp, url_prefix='/admin')
        app.register_blueprint(approvals_bp, url_prefix='/approvals')
        app.register_blueprint(user_bp, url_prefix='/user')

    # ── Global Error Handlers ───────────────────────────────────────
    from app.error_handlers import register_error_handlers
    register_error_handlers(app)

    # ── Custom Jinja2 Filters ───────────────────────────────────────
    @app.template_filter('format_inr')
    def format_inr(amount):
        """Format value with strict Indian Numbering System."""
        if amount is None:
            return "Rs. 0"
        try:
            s = str(int(float(amount)))
        except (ValueError, TypeError):
            return f"Rs. {amount}"
        if len(s) <= 3:
            return f"Rs. {s}"
        last_three = s[-3:]
        remaining = s[:-3]
        if remaining:
            # Group remaining digits in pairs from right
            grouped = ','.join([remaining[max(i-2, 0):i] for i in range(len(remaining), 0, -2)][::-1])
            return f"Rs. {grouped},{last_three}"
        return f"Rs. {last_three}"

    @app.context_processor
    def inject_greeting_state():
        """Provide greeting state based on login history."""
        from flask_login import current_user
        if current_user.is_authenticated:
            # If last_login exists and is not today (or just previously set), 
            # we can consider them returning. 
            # In auth.py, we set session['is_new_user'].
            is_new = session.get('is_new_user', False)
            return {'is_returning_user': not is_new}
        return {'is_returning_user': False}

    @app.context_processor
    def inject_admin_contact():
        """Globally provide admin contact info for 'Contact Us' sections."""
        from app.models.user import User, UserRole
        # Fetch the primary administrator (first admin created)
        admin = User.query.filter_by(role=UserRole.Admin).order_by(User.id.asc()).first()
        if admin:
            return {
                'admin_email': admin.email,
                'admin_phone': admin.contact_number or 'Not provided'
            }
        # Dynamic fallbacks
        return {
            'admin_email': 'admin@eventflow.org',
            'admin_phone': 'System Administrator'
        }

    # ── Security Headers (Phase 6) ──────────────────────────────────
    @app.after_request
    def set_security_headers(response):
        """Add security headers to every response."""
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        if not app.debug:
            response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        return response

    # ── Make session permanent by default ───────────────────────────
    @app.before_request
    def check_maintenance_mode():
        """Block non-admin users if maintenance mode is enabled."""
        from app.models.config import SystemConfiguration
        from flask_login import current_user
        from flask import render_template, request

        # Allow access to static files and admin login
        if request.endpoint and (
            'static' in request.endpoint or 
            'auth.login' in request.endpoint or 
            'auth.logout' in request.endpoint or
            (current_user.is_authenticated and current_user.role.name == 'Admin')
        ):
            return None

        is_maintenance = SystemConfiguration.get_setting('maintenance_mode', False)
        if is_maintenance:
            message = SystemConfiguration.get_setting('maintenance_message', 'Site is under maintenance.')
            return render_template('errors/503.html', message=message), 503

    @app.before_request
    def make_session_permanent():
        """Ensure sessions expire after PERMANENT_SESSION_LIFETIME of inactivity."""
        session.permanent = True

    # ── Static Asset Optimization (Phase 7) ─────────────────────────
    @app.after_request
    def set_cache_control(response):
        """Add Cache-Control headers for static assets to improve performance."""
        if request.path.startswith('/static/'):
            # Cache static assets for 1 hour by default (3600 seconds)
            response.headers['Cache-Control'] = 'public, max-age=3600'
        return response

    return app
