"""
Database initialization script.
This script creates all tables and initial data.
"""
import os
import sys

# Add the parent directory to the path so we can import app modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app, db

def init_db():
    """Initialize the database."""
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully.")

if __name__ == '__main__':
    init_db()