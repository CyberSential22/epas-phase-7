"""
Event Planner and Approval System - Configuration
Objective 5: Final System Polishing & Configuration Management.
Separates environment-specific settings with a focus on security and performance.
"""
import os
from datetime import timedelta
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    """Base configuration common to all environments."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'default-development-key-epas-7'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Session Security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
    
    # Flask-Limiter
    RATELIMIT_ENABLED = True
    RATELIMIT_HEADERS_ENABLED = True
    
    # Audit Logging Constants
    AUDIT_LOG_DETAIL_MAX_LENGTH = 1000

class DevelopmentConfig(Config):
    """Development configuration with debugging enabled."""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'instance', 'dev.db')
    SESSION_COOKIE_SECURE = False
    RATELIMIT_ENABLED = False

class TestingConfig(Config):
    """Configuration for unit tests."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False
    RATELIMIT_ENABLED = False

class ProductionConfig(Config):
    """Production configuration with strict security protocols."""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    
    # In production, all these must be set
    @classmethod
    def init_app(cls, app):
        """Verify production readiness."""
        assert os.environ.get('SECRET_KEY') is not None, "SECRET_KEY must be set in Environment!"
        assert os.environ.get('DATABASE_URL') is not None, "DATABASE_URL must be set in Environment!"

config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
