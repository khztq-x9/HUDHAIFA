# Finance Ledger - Project Summary

## Project Overview
A comprehensive Windows desktop application for financial accounting with full Arabic language support and RTL (Right-to-Left) layout. Built with Python 3.11, PySide6 (Qt), and SQLite database.

## Key Features
✅ **Full Arabic Support**: Complete RTL layout with Arabic text
✅ **Income Management**: Add, edit, delete income records with categories
✅ **Expense Management**: Add, edit, delete expense records with categories
✅ **Financial Reports**: Monthly, date range, and overall summaries
✅ **Data Export**: PDF, Excel, and CSV export capabilities
✅ **Automatic Backups**: Scheduled database backups
✅ **Search & Filter**: Advanced filtering by date, category, and text
✅ **Charts & Graphs**: Visual representation of financial data
✅ **Settings Management**: Organization details, currency, backup paths

## Technical Architecture

### Frontend (UI Layer)
- **PySide6 (Qt6)**: Modern Qt bindings for Python
- **RTL Support**: Full right-to-left layout for Arabic
- **Responsive Design**: Tabbed interface with tables and forms
- **Arabic Fonts**: Proper Arabic text rendering

### Backend (Data Layer)
- **SQLite Database**: Local file-based database (finance.db)
- **DAO Pattern**: Data Access Objects for clean separation
- **Decimal Arithmetic**: Precise financial calculations
- **Transaction Support**: ACID compliance for data integrity

### Business Logic
- **Financial Service**: Core business logic and calculations
- **Monthly Summaries**: Automatic monthly financial summaries
- **Saving Ratios**: Net income vs. total income calculations
- **Data Validation**: Input validation and error handling

### Export System
- **PDF Reports**: Professional PDF generation with ReportLab
- **Excel Export**: Multi-sheet Excel files with OpenPyXL
- **CSV Export**: Simple data export for external analysis
- **RTL Layout**: Proper Arabic text direction in exports

## Project Structure
```
FinanceLedger/
├── models/           # Data models (Income, Expense, etc.)
├── dao/             # Data Access Objects
├── ui/              # User interface components
├── reports/         # Export and reporting modules
├── assets/          # Resources and assets
├── tests/           # Unit tests
├── main.py          # Application entry point
├── run.py           # Alternative run script
├── build.py         # PyInstaller build script
├── requirements.txt # Python dependencies
├── README.md        # Arabic user documentation
├── INSTALL.md       # Installation guide
├── DEPLOYMENT.md    # Deployment instructions
└── example_data.csv # Sample data for testing
```

## Dependencies
- **PySide6**: Qt6 bindings for Python
- **ReportLab**: PDF generation
- **OpenPyXL**: Excel file handling
- **Pandas**: Data manipulation
- **Matplotlib**: Chart generation
- **PyInstaller**: Executable packaging

## Installation & Usage

### Quick Start
1. Install Python 3.11+
2. Install dependencies: `pip install -r requirements.txt`
3. Run application: `python main.py`

### Build Executable
1. Run build script: `python build.py`
2. Find EXE in: `dist/FinanceLedger.exe`

## Database Schema

### Incomes Table
- id (INTEGER PRIMARY KEY)
- date (TEXT ISO-8601)
- source (TEXT)
- category (TEXT)
- description (TEXT)
- amount (NUMERIC)

### Expenses Table
- id (INTEGER PRIMARY KEY)
- date (TEXT ISO-8601)
- category (TEXT)
- description (TEXT)
- amount (NUMERIC)

### Settings Table
- key (TEXT PRIMARY KEY)
- value (TEXT)

## Key Functions

### Financial Calculations
- Monthly income/expense totals
- Net profit/loss calculations
- Saving ratio percentages
- Date range summaries

### Data Management
- CRUD operations for incomes/expenses
- Category management
- Search and filtering
- Data validation

### Export Capabilities
- PDF reports with Arabic RTL
- Excel files with multiple sheets
- CSV data export
- Professional formatting

## Testing
- Unit tests for financial calculations
- Database operation tests
- UI component tests
- Export functionality tests

## Deployment
- Single EXE file with PyInstaller
- Portable database file
- Automatic backup system
- Cross-Windows compatibility

## Future Enhancements
- Multi-currency support
- Advanced reporting
- Data import capabilities
- Cloud backup options
- Mobile companion app

## License
Open source project available for personal and commercial use.

## Version
Current: 1.0.0
Release Date: December 2024
