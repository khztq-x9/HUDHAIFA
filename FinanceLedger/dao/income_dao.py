import sqlite3
from decimal import Decimal
from datetime import date, datetime
from typing import List, Optional
from models.models import Income
from models.database import DatabaseManager

class IncomeDAO:
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
    
    def add_income(self, income: Income) -> int:
        """Add a new income record and return the ID"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO incomes (date, source, category, description, amount)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                income.date.isoformat(),
                income.source,
                income.category,
                income.description,
                str(income.amount)
            ))
            conn.commit()
            return cursor.lastrowid
    
    def update_income(self, income: Income) -> bool:
        """Update an existing income record"""
        if not income.id:
            return False
        
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE incomes 
                SET date = ?, source = ?, category = ?, description = ?, amount = ?
                WHERE id = ?
            ''', (
                income.date.isoformat(),
                income.source,
                income.category,
                income.description,
                str(income.amount),
                income.id
            ))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_income(self, income_id: int) -> bool:
        """Delete an income record by ID"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM incomes WHERE id = ?', (income_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def get_income_by_id(self, income_id: int) -> Optional[Income]:
        """Get income record by ID"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, date, source, category, description, amount
                FROM incomes WHERE id = ?
            ''', (income_id,))
            
            row = cursor.fetchone()
            if row:
                return Income(
                    id=row[0],
                    date=date.fromisoformat(row[1]),
                    source=row[2],
                    category=row[3],
                    description=row[4],
                    amount=Decimal(row[5])
                )
            return None
    
    def get_all_incomes(self, 
                       start_date: Optional[date] = None,
                       end_date: Optional[date] = None,
                       category: Optional[str] = None,
                       search_text: Optional[str] = None) -> List[Income]:
        """Get all incomes with optional filtering"""
        query = '''
            SELECT id, date, source, category, description, amount
            FROM incomes WHERE 1=1
        '''
        params = []
        
        if start_date:
            query += ' AND date >= ?'
            params.append(start_date.isoformat())
        
        if end_date:
            query += ' AND date <= ?'
            params.append(end_date.isoformat())
        
        if category:
            query += ' AND category = ?'
            params.append(category)
        
        if search_text:
            query += ' AND (source LIKE ? OR description LIKE ?)'
            params.extend([f'%{search_text}%', f'%{search_text}%'])
        
        query += ' ORDER BY date DESC'
        
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            
            incomes = []
            for row in cursor.fetchall():
                incomes.append(Income(
                    id=row[0],
                    date=date.fromisoformat(row[1]),
                    source=row[2],
                    category=row[3],
                    description=row[4],
                    amount=Decimal(row[5])
                ))
            return incomes
    
    def get_monthly_income(self, year: int, month: int) -> Decimal:
        """Get total income for a specific month"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT COALESCE(SUM(amount), 0)
                FROM incomes 
                WHERE strftime('%Y', date) = ? AND strftime('%m', date) = ?
            ''', (str(year), f'{month:02d}'))
            
            result = cursor.fetchone()
            return Decimal(result[0]) if result[0] else Decimal('0')
    
    def get_categories(self) -> List[str]:
        """Get all unique income categories"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT DISTINCT category FROM incomes ORDER BY category')
            return [row[0] for row in cursor.fetchall()]
