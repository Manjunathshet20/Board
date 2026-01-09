#!/usr/bin/env python3
"""
Script to recreate the database with the new schema
"""

import os
import sys
import sqlite3

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app import app, db

def recreate_database():
    """Recreate the database with the new schema"""
    print("Recreating database with new schema...")
    
    with app.app_context():
        # Drop all tables
        db.drop_all()
        print("Dropped all existing tables")
        
        # Create all tables with new schema
        db.create_all()
        print("Created new tables with updated schema")
        
        print("Database recreation completed successfully!")

if __name__ == "__main__":
    recreate_database()

