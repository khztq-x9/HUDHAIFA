import sqlite3
from decimal import Decimal
from datetime import date
from typing import List, Optional
from models.models import Expense
from models.database import DatabaseManager

class ExpenseDAO:
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
    
    def add_expense(self, expense: Expense) -> int:
        """Add a new expense record and return the ID"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO expenses (date, category, description, amount)
                VALUES (?, ?, ?, ?)
            ''', (
                expense.date.isoformat(),
                expense.category,
                expense.description,
                str(expense.amount)
            ))
            conn.commit()
            return cursor.lastrowid
    
    def update_expense(self, expense: Expense) -> bool:
        """Update an existing expense record"""
        if not expense.id:
            return False
        
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE expenses 
                SET date = ?, category = ?, description = ?, amount = ?
                WHERE id = ?
            ''', (
                expense.date.isoformat(),
                expense.category,
                expense.description,
                str(expense.amount),
                expense.id
            ))
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense record by ID"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def get_expense_by_id(self, expense_id: int) -> Optional[Expense]:
        """Get expense record by ID"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, date, category, description, amount
                FROM expenses WHERE id = ?
            ''', (expense_id,))
            
            row = cursor.fetchone()
            if row:
                return Expense(
                    id=row[0],
                    date=date.fromisoformat(row[1]),
                    category=row[2],
                    description=row[3],
                    amount=Decimal(row[4])
                )
            return None
    
    def get_all_expenses(self, 
                        start_date: Optional[date] = None,
                        end_date: Optional[date] = None,
                        category: Optional[str] = None,
                        search_text: Optional[str] = None) -> List[Expense]:
        """Get all expenses with optional filtering"""
        query = '''
            SELECT id, date, category, description, amount
            FROM expenses WHERE 1=1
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
            query += ' AND description LIKE ?'
            params.append(f'%{search_text}%')
        
        query += ' ORDER BY date DESC'
        
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            
            expenses = []
            for row in cursor.fetchall():
                expenses.append(Expense(
                    id=row[0],
                    date=date.fromisoformat(row[1]),
                    category=row[2],
                    description=row[3],
                    amount=Decimal(row[4])
                ))
            return expenses
    
    def get_monthly_expense(self, year: int, month: int) -> Decimal:
        """Get total expense for a specific month"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT COALESCE(SUM(amount), 0)
                FROM expenses 
                WHERE strftime('%Y', date) = ? AND strftime('%m', date) = ?
            ''', (str(year), f'{month:02d}'))
            
            result = cursor.fetchone()
            return Decimal(result[0]) if result[0] else Decimal('0')
    
    def get_categories(self) -> List[str]:
        """Get all unique expense categories"""
        with sqlite3.connect(self.db_manager.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT DISTINCT category FROM expenses ORDER BY category')
            return [row[0] for row in cursor.fetchall()]
