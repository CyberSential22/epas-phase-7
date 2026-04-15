"""
Migration Script - Phase 7/8
Safely adds version_id columns to users/events tables.
Handles SQLite's 'duplicate column' error gracefully via column existence checks.
"""
import sys
import os
import sqlite3

# Add project root to path so 'app' can be found
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from sqlalchemy import text, inspect


def column_exists(inspector, table_name, column_name):
    """Check if a column already exists in a table using SQLAlchemy inspector."""
    columns = [col['name'] for col in inspector.get_columns(table_name)]
    return column_name in columns


def migrate():
    app = create_app('development')
    with app.app_context():
        inspector = inspect(db.engine)
        
        # ── Phase 8: Create any new tables (e.g. departments) ───────
        db.create_all()
        
        # ── Users table: version_id ─────────────────────────────────
        print("Checking/Adding version_id to users...")
        if column_exists(inspector, 'users', 'version_id'):
            print("  Info: Column 'version_id' already exists in users. Skipping.")
        else:
            try:
                with db.engine.connect() as conn:
                    conn.execute(text("ALTER TABLE users ADD COLUMN version_id INTEGER DEFAULT 1 NOT NULL"))
                    conn.commit()
                print("  Success: Added column 'version_id' to users.")
            except Exception as e:
                if 'duplicate column' in str(e).lower():
                    print(f"  Info: 'version_id' already exists in users (caught duplicate). Skipping.")
                else:
                    print(f"  Warning: Unexpected error: {str(e)}")
                    # don't raise

        # ── Events table: version_id ────────────────────────────────
        print("Checking/Adding version_id to events...")
        if column_exists(inspector, 'events', 'version_id'):
            print("  Info: Column 'version_id' already exists in events. Skipping.")
        else:
            try:
                with db.engine.connect() as conn:
                    conn.execute(text("ALTER TABLE events ADD COLUMN version_id INTEGER DEFAULT 1 NOT NULL"))
                    conn.commit()
                print("  Success: Added column 'version_id' to events.")
            except Exception as e:
                if 'duplicate column' in str(e).lower():
                    print(f"  Info: 'version_id' already exists in events (caught duplicate). Skipping.")
                else:
                    print(f"  Warning: Unexpected error: {str(e)}")
            
        # ── AuditLogs table: username_snapshot ────────────────────────────────
        print("Checking/Adding username_snapshot to audit_logs...")
        if column_exists(inspector, 'audit_logs', 'username_snapshot'):
            print("  Info: Column 'username_snapshot' already exists in audit_logs. Skipping.")
        else:
            try:
                with db.engine.connect() as conn:
                    conn.execute(text("ALTER TABLE audit_logs ADD COLUMN username_snapshot VARCHAR(64)"))
                    conn.commit()
                print("  Success: Added column 'username_snapshot' to audit_logs.")
            except Exception as e:
                if 'duplicate column' in str(e).lower():
                    print(f"  Info: 'username_snapshot' already exists in audit_logs (caught duplicate). Skipping.")
                else:
                    print(f"  Warning: Unexpected error: {str(e)}")
                    
        print("Migration completed successfully.")


if __name__ == '__main__':
    migrate()
