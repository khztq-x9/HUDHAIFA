from decimal import Decimal
from datetime import date, datetime
from typing import List, Optional
from models.models import Income, Expense, MonthlySummary, FinancialReport
from dao.income_dao import IncomeDAO
from dao.expense_dao import ExpenseDAO

class FinancialService:
    def __init__(self, income_dao: IncomeDAO, expense_dao: ExpenseDAO):
        self.income_dao = income_dao
        self.expense_dao = expense_dao
    
    def get_monthly_summary(self, year: int, month: int) -> MonthlySummary:
        """Get financial summary for a specific month"""
        total_income = self.income_dao.get_monthly_income(year, month)
        total_expense = self.expense_dao.get_monthly_expense(year, month)
        net = total_income - total_expense
        
        # Calculate saving ratio
        saving_ratio = Decimal('0')
        if total_income > 0:
            saving_ratio = (net / total_income) * 100
        
        return MonthlySummary(
            year=year,
            month=month,
            total_income=total_income,
            total_expense=total_expense,
            net=net,
            saving_ratio=saving_ratio
        )
    
    def get_date_range_summary(self, start_date: date, end_date: date) -> FinancialReport:
        """Get financial summary for a date range"""
        incomes = self.income_dao.get_all_incomes(start_date, end_date)
        expenses = self.expense_dao.get_all_expenses(start_date, end_date)
        
        total_income = sum(income.amount for income in incomes)
        total_expense = sum(expense.amount for expense in expenses)
        net = total_income - total_expense
        
        # Calculate saving ratio
        saving_ratio = Decimal('0')
        if total_income > 0:
            saving_ratio = (net / total_income) * 100
        
        # Group by month for monthly summaries
        monthly_summaries = []
        current_date = start_date.replace(day=1)
        
        while current_date <= end_date:
            year = current_date.year
            month = current_date.month
            
            monthly_summary = self.get_monthly_summary(year, month)
            monthly_summaries.append(monthly_summary)
            
            # Move to next month
            if month == 12:
                current_date = current_date.replace(year=year + 1, month=1)
            else:
                current_date = current_date.replace(month=month + 1)
        
        period = f"من {start_date.strftime('%Y-%m-%d')} إلى {end_date.strftime('%Y-%m-%d')}"
        
        return FinancialReport(
            period=period,
            total_income=total_income,
            total_expense=total_expense,
            net=net,
            saving_ratio=saving_ratio,
            monthly_summaries=monthly_summaries,
            details={'incomes': incomes, 'expenses': expenses}
        )
    
    def get_overall_summary(self) -> FinancialReport:
        """Get overall financial summary"""
        incomes = self.income_dao.get_all_incomes()
        expenses = self.expense_dao.get_all_expenses()
        
        total_income = sum(income.amount for income in incomes)
        total_expense = sum(expense.amount for expense in expenses)
        net = total_income - total_expense
        
        # Calculate saving ratio
        saving_ratio = Decimal('0')
        if total_income > 0:
            saving_ratio = (net / total_income) * 100
        
        # Get monthly summaries for the last 12 months
        current_date = date.today()
        monthly_summaries = []
        
        for i in range(12):
            year = current_date.year
            month = current_date.month - i
            
            if month <= 0:
                month += 12
                year -= 1
            
            monthly_summary = self.get_monthly_summary(year, month)
            monthly_summaries.append(monthly_summary)
        
        return FinancialReport(
            period="إجمالي المدة",
            total_income=total_income,
            total_expense=total_expense,
            net=net,
            saving_ratio=saving_ratio,
            monthly_summaries=monthly_summaries,
            details={'incomes': incomes, 'expenses': expenses}
        )
