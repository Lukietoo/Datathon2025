"""Database management for expense tracker"""

import sqlite3
import os
from datetime import datetime


class Database:
    """Handles all database operations"""

    def __init__(self, db_path='expenses.db'):
        """Initialize database connection"""
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self._create_tables()

    def _create_tables(self):
        """Create necessary database tables"""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()

    def execute(self, query, params=()):
        """Execute a query and return cursor"""
        self.cursor.execute(query, params)
        self.conn.commit()
        return self.cursor

    def fetchall(self, query, params=()):
        """Fetch all results from a query"""
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def fetchone(self, query, params=()):
        """Fetch one result from a query"""
        self.cursor.execute(query, params)
        return self.cursor.fetchone()

    def close(self):
        """Close database connection"""
        self.conn.close()
