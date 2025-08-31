#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for financial calculations
"""

import unittest
from decimal import Decimal
from datetime import date
from models.models import Income, Expense, MonthlySummary
from dao.financial_service import FinancialService
from dao.income_dao import IncomeDAO
from dao.expense_dao import ExpenseDAO
from models.database import DatabaseManager

class TestFinancialCalculations(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures"""
        # Use in-memory database for testing
        self.db_manager = DatabaseManager(":memory:")
        self.income_dao = IncomeDAO(self.db_manager)
        self.expense_dao = ExpenseDAO(self.db_manager)
        self.financial_service = FinancialService(self.income_dao, self.expense_dao)
    
    def test_monthly_summary_calculation(self):
        """Test monthly summary calculations"""
        # Add test income
        income = Income(
            id=None,
            date=date(2024, 1, 15),
            source="راتب",
            category="الراتب",
            description="راتب شهر يناير",
            amount=Decimal("5000.00")
        )
        self.income_dao.add_income(income)
        
        # Add test expense
        expense = Expense(
            id=None,
            date=date(2024, 1, 20),
            category="الإسكان",
            description="إيجار",
            amount=Decimal("1200.00")
        )
        self.expense_dao.add_expense(expense)
        
        # Get monthly summary
        summary = self.financial_service.get_monthly_summary(2024, 1)
        
        # Assertions
        self.assertEqual(summary.total_income, Decimal("5000.00"))
        self.assertEqual(summary.total_expense, Decimal("1200.00"))
        self.assertEqual(summary.net, Decimal("3800.00"))
        self.assertEqual(summary.saving_ratio, Decimal("76.0"))  # 76%
    
    def test_decimal_precision(self):
        """Test decimal precision for financial calculations"""
        # Add income with decimal precision
        income = Income(
            id=None,
            date=date(2024, 1, 15),
            source="عمل إضافي",
            category="العمل الحر",
            description="تصميم موقع",
            amount=Decimal("1234.56")
        )
        self.income_dao.add_income(income)
        
        # Add expense with decimal precision
        expense = Expense(
            id=None,
            date=date(2024, 1, 20),
            category="طعام",
            description="مطعم",
            amount=Decimal("89.99")
        )
        self.expense_dao.add_expense(expense)
        
        # Get monthly summary
        summary = self.financial_service.get_monthly_summary(2024, 1)
        
        # Assertions - should maintain precision
        self.assertEqual(summary.total_income, Decimal("1234.56"))
        self.assertEqual(summary.total_expense, Decimal("89.99"))
        self.assertEqual(summary.net, Decimal("1144.57"))
    
    def test_zero_income_saving_ratio(self):
        """Test saving ratio calculation when income is zero"""
        # Add only expense
        expense = Expense(
            id=None,
            date=date(2024, 1, 20),
            category="طعام",
            description="مطعم",
            amount=Decimal("100.00")
        )
        self.expense_dao.add_expense(expense)
        
        # Get monthly summary
        summary = self.financial_service.get_monthly_summary(2024, 1)
        
        # Assertions
        self.assertEqual(summary.total_income, Decimal("0"))
        self.assertEqual(summary.total_expense, Decimal("100.00"))
        self.assertEqual(summary.net, Decimal("-100.00"))
        self.assertEqual(summary.saving_ratio, Decimal("0"))  # Should be 0 when no income

if __name__ == '__main__':
    unittest.main()
