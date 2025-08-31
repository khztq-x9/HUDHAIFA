#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Finance Ledger - دفتر المالية
A simple accounting tool for managing incomes and expenses
"""

import sys
import os
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow

def main():
    """Main application entry point"""
    # Create Qt application
    app = QApplication(sys.argv)
    app.setApplicationName("Finance Ledger")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("Finance Ledger")
    
    # Set application properties for RTL support
    app.setLayoutDirection(Qt.RightToLeft)
    
    # Create and show main window
    window = MainWindow()
    window.show()
    
    # Run application
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
