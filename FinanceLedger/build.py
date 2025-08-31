#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build script for Finance Ledger application
"""

import os
import subprocess
import sys

def build_exe():
    """Build the executable using PyInstaller"""
    print("Building Finance Ledger executable...")
    
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--noconfirm",
        "--onefile",
        "--windowed",
        "--name", "FinanceLedger",
        "--add-data", "assets:assets",
        "--icon", "assets/icon.ico",
        "main.py"
    ]
    
    try:
        subprocess.run(cmd, check=True)
        print("Build completed successfully!")
        print("Executable created in: dist/FinanceLedger.exe")
    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")
        return False
    except FileNotFoundError:
        print("PyInstaller not found. Please install it first:")
        print("pip install pyinstaller")
        return False
    
    return True

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        print("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to install dependencies: {e}")
        return False

if __name__ == "__main__":
    print("Finance Ledger Build Script")
    print("=" * 30)
    
    # Check if we're in the right directory
    if not os.path.exists("main.py"):
        print("Error: main.py not found. Please run this script from the project root directory.")
        sys.exit(1)
    
    # Install dependencies first
    if not install_dependencies():
        print("Failed to install dependencies. Exiting.")
        sys.exit(1)
    
    # Build the executable
    if build_exe():
        print("\nBuild completed successfully!")
        print("You can now run FinanceLedger.exe from the dist/ folder.")
    else:
        print("\nBuild failed. Please check the error messages above.")
        sys.exit(1)
