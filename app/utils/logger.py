import logging
import os
from logging.handlers import RotatingFileHandler
from flask import request, has_request_context
from flask_login import current_user
from app.utils.ip_utils import get_client_ip

class ContextualFormatter(logging.Formatter):
    """
    Custom formatter that adds context (User ID, IP Address) to log records.
    """
    def format(self, record):
        if has_request_context():
            record.ip = get_client_ip(request)
            record.user_id = current_user.get_id() if current_user.is_authenticated else 'Guest'
            record.path = request.path
            record.method = request.method
        else:
            record.ip = 'Internal'
            record.user_id = 'System'
            record.path = 'N/A'
            record.method = 'N/A'
        
        return super().format(record)

def setup_logger(app):
    """
    Configures structured, rotating logging for the Event Planner and Approval System.
    Severity levels supported: DEBUG, INFO, WARNING, ERROR, CRITICAL.
    """
    if not os.path.exists('instance'):
        os.makedirs('instance')

    # Log format: Timestamp | Level | Source | User | IP | Message
    log_format = '[%(asctime)s.%(msecs)03d] [%(levelname)s] [%(module)s] [User:%(user_id)s] [IP:%(ip)s] %(message)s'
    date_format = '%Y-%m-%d %H:%M:%S'
    
    formatter = ContextualFormatter(log_format, date_format)

    # ── Rotating File Handler (Objective 2: File Rotation) ──────────
    # Max size 5MB, keep 3 backups as per Phase 7 requirements
    file_handler = RotatingFileHandler(
        'instance/application.log', 
        maxBytes=5 * 1024 * 1024, 
        backupCount=3
    )
    file_handler.setFormatter(formatter)
    
    # ── Console Handler ─────────────────────────────────────────────
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # ── Level Configuration ─────────────────────────────────────────
    if app.config.get('DEBUG'):
        app.logger.setLevel(logging.DEBUG)
        file_handler.setLevel(logging.DEBUG)
        console_handler.setLevel(logging.DEBUG)
    else:
        app.logger.setLevel(logging.INFO)
        file_handler.setLevel(logging.INFO)
        console_handler.setLevel(logging.INFO)

    # Remove default handlers if any and add our structured ones
    app.logger.handlers = []
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)
    
    # Explicitly register handlers with the root logger to catch everything
    logging.getLogger('werkzeug').addHandler(file_handler)
    
    app.logger.info('Event Planner and Approval System - Logging Subsystem Initialized')

