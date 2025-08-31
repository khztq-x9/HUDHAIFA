import sqlite3
from typing import Optional
from models.database import DatabaseManager

class SettingsDAO:
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
    
    def get_setting(self, key: str) -> Optional[str]:
        """Get a setting value by key"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT value FROM settings WHERE key = ?', (key,))
            row = cursor.fetchone()
            return row[0] if row else None
    
    def set_setting(self, key: str, value: str) -> bool:
        """Set a setting value"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)
            ''', (key, value))
            conn.commit()
            return True
    
    def get_all_settings(self) -> dict:
        """Get all settings as a dictionary"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT key, value FROM settings')
            return {row[0]: row[1] for row in cursor.fetchall()}
