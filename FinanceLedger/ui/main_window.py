import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QTabWidget, 
                               QVBoxLayout, QWidget, QMessageBox, QShortcut)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QKeySequence, QFont
from PySide6.QtWidgets import QApplication

from ui.income_tab import IncomeTab
from ui.expense_tab import ExpenseTab
from ui.reports_tab import ReportsTab
from ui.settings_tab import SettingsTab
from models.database import DatabaseManager
from dao.income_dao import IncomeDAO
from dao.expense_dao import ExpenseDAO
from dao.settings_dao import SettingsDAO
from dao.financial_service import FinancialService

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("دفتر المالية - Finance Ledger")
        self.setGeometry(100, 100, 1200, 800)
        
        # Set RTL layout
        self.setLayoutDirection(Qt.RightToLeft)
        
        # Initialize database and DAOs
        self.db_manager = DatabaseManager()
        self.income_dao = IncomeDAO(self.db_manager)
        self.expense_dao = ExpenseDAO(self.db_manager)
        self.settings_dao = SettingsDAO(self.db_manager)
        self.financial_service = FinancialService(self.income_dao, self.expense_dao)
        
        # Setup UI
        self.setup_ui()
        self.setup_shortcuts()
        self.setup_auto_backup()
        
        # Load settings
        self.load_settings()
    
    def setup_ui(self):
        """Setup the main UI components"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        self.tab_widget.setLayoutDirection(Qt.RightToLeft)
        
        # Create tabs
        self.income_tab = IncomeTab(self.income_dao, self.financial_service)
        self.expense_tab = ExpenseTab(self.expense_dao, self.financial_service)
        self.reports_tab = ReportsTab(self.financial_service)
        self.settings_tab = SettingsTab(self.settings_dao)
        
        # Add tabs to widget
        self.tab_widget.addTab(self.income_tab, "الإيرادات")
        self.tab_widget.addTab(self.expense_tab, "المصروفات")
        self.tab_widget.addTab(self.reports_tab, "التقارير")
        self.tab_widget.addTab(self.settings_tab, "الإعدادات")
        
        layout.addWidget(self.tab_widget)
        
        # Set Arabic font
        self.set_arabic_font()
    
    def set_arabic_font(self):
        """Set Arabic font for the application"""
        arabic_font = QFont("Arial", 10)
        arabic_font.setStyleStrategy(QFont.PreferArabic)
        self.setFont(arabic_font)
        
        # Apply font to all widgets
        app = QApplication.instance()
        if app:
            app.setFont(arabic_font)
    
    def setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        # Ctrl+N for Add
        add_shortcut = QShortcut(QKeySequence("Ctrl+N"), self)
        add_shortcut.activated.connect(self.add_new_record)
        
        # Ctrl+S for Save
        save_shortcut = QShortcut(QKeySequence("Ctrl+S"), self)
        save_shortcut.activated.connect(self.save_record)
        
        # Delete for Delete
        delete_shortcut = QShortcut(QKeySequence("Delete"), self)
        delete_shortcut.activated.connect(self.delete_record)
        
        # Ctrl+F for Search
        search_shortcut = QShortcut(QKeySequence("Ctrl+F"), self)
        search_shortcut.activated.connect(self.search_records)
    
    def setup_auto_backup(self):
        """Setup automatic backup timer"""
        self.backup_timer = QTimer()
        self.backup_timer.timeout.connect(self.auto_backup)
        
        # Get backup interval from settings (default 30 minutes)
        interval = self.settings_dao.get_setting('auto_backup_interval')
        if interval:
            interval = int(interval) * 60 * 1000  # Convert to milliseconds
        else:
            interval = 30 * 60 * 1000  # 30 minutes default
        
        self.backup_timer.start(interval)
    
    def add_new_record(self):
        """Add new record based on current tab"""
        current_tab = self.tab_widget.currentWidget()
        if hasattr(current_tab, 'add_record'):
            current_tab.add_record()
    
    def save_record(self):
        """Save current record based on current tab"""
        current_tab = self.tab_widget.currentWidget()
        if hasattr(current_tab, 'save_record'):
            current_tab.save_record()
    
    def delete_record(self):
        """Delete current record based on current tab"""
        current_tab = self.tab_widget.currentWidget()
        if hasattr(current_tab, 'delete_record'):
            current_tab.delete_record()
    
    def search_records(self):
        """Search records based on current tab"""
        current_tab = self.tab_widget.currentWidget()
        if hasattr(current_tab, 'search_records'):
            current_tab.search_records()
    
    def auto_backup(self):
        """Perform automatic backup"""
        try:
            backup_path = self.settings_dao.get_setting('backup_path')
            if backup_path:
                self.db_manager.backup_database(backup_path)
        except Exception as e:
            print(f"Auto backup failed: {e}")
    
    def load_settings(self):
        """Load application settings"""
        # Load window geometry and state if available
        pass
    
    def closeEvent(self, event):
        """Handle application close event"""
        # Perform final backup
        try:
            backup_path = self.settings_dao.get_setting('backup_path')
            if backup_path:
                self.db_manager.backup_database(backup_path)
        except Exception as e:
            print(f"Final backup failed: {e}")
        
        event.accept()
