#!/usr/bin/env python3
"""
Script to completely recreate the database with the correct schema
"""

import os
import sys
import sqlite3

# Add the backend directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

def fix_database():
    """Force recreate the database with correct schema"""
    print("Fixing database schema...")
    
    # Remove the old database file
    db_path = os.path.join(os.path.dirname(__file__), 'backend', 'instance', 'users.db')
    if os.path.exists(db_path):
        os.remove(db_path)
        print("Removed old database file")
    
    # Create a new database with the correct schema
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create the users table with all the new columns
    cursor.execute('''
        CREATE TABLE user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name VARCHAR(100) NOT NULL,
            last_name VARCHAR(100) NOT NULL,
            email VARCHAR(150) UNIQUE NOT NULL,
            phone VARCHAR(20) NOT NULL,
            company VARCHAR(200) NOT NULL,
            employees VARCHAR(50) NOT NULL,
            job_level VARCHAR(100) NOT NULL,
            job_function VARCHAR(100) NOT NULL,
            country VARCHAR(100) NOT NULL,
            password VARCHAR(150) NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    
    print("Created new database with correct schema!")
    print("Database is ready for use.")

if __name__ == "__main__":
    fix_database()

