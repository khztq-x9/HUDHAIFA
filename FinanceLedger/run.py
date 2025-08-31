#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple run script for Finance Ledger
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    """Main entry point"""
    try:
        # Import and run the main application
        from ui.main_window import MainWindow
        from PySide6.QtWidgets import QApplication
        from PySide6.QtCore import Qt
        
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
        
        print("Finance Ledger started successfully!")
        print("Press Ctrl+C to exit...")
        
        # Run application
        sys.exit(app.exec())
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Please install required dependencies:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
