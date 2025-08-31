import sqlite3
import os
from decimal import Decimal
from datetime import datetime
from typing import List, Dict, Optional, Tuple

class DatabaseManager:
    def __init__(self, db_path: str = "finance.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database with required tables and indexes"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Create incomes table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS incomes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    source TEXT NOT NULL,
                    category TEXT NOT NULL,
                    description TEXT,
                    amount NUMERIC NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create expenses table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    category TEXT NOT NULL,
                    description TEXT,
                    amount NUMERIC NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create settings table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
            ''')
            
            # Create indexes for better performance
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_incomes_date ON incomes(date)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_incomes_category ON incomes(category)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_expenses_date ON expenses(date)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_expenses_category ON expenses(category)')
            
            # Insert default settings
            cursor.execute('''
                INSERT OR IGNORE INTO settings (key, value) VALUES 
                ('organization_name', 'شركة المالية'),
                ('currency_symbol', 'ر.س'),
                ('backup_path', './backups'),
                ('auto_backup_interval', '30')
            ''')
            
            conn.commit()
    
    def backup_database(self, backup_path: str = None):
        """Create a backup of the database"""
        if not backup_path:
            backup_path = f"./backups/finance_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
        
        # Ensure backup directory exists
        os.makedirs(os.path.dirname(backup_path), exist_ok=True)
        
        # Copy database file
        import shutil
        shutil.copy2(self.db_path, backup_path)
        return backup_path
