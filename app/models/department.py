"""
Department Model - Phase 8
Stores department names for dynamic selection at registration.
"""
from app import db
from datetime import datetime, timezone


class Department(db.Model):
    """Dynamic department table managed by Admin."""
    __tablename__ = 'departments'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False, index=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'<Department {self.name}>'
