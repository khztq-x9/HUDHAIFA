from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget,
                               QTableWidgetItem, QPushButton, QLabel, QLineEdit,
                               QComboBox, QDateEdit, QMessageBox, QHeaderView,
                               QDialog, QFormLayout, QTextEdit)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont
from decimal import Decimal
from datetime import date

from models.models import Expense
from dao.expense_dao import ExpenseDAO
from dao.financial_service import FinancialService

class ExpenseTab(QWidget):
    def __init__(self, expense_dao: ExpenseDAO, financial_service: FinancialService):
        super().__init__()
        self.expense_dao = expense_dao
        self.financial_service = financial_service
        self.current_expense = None
        self.setup_ui()
        self.load_data()
    
    def setup_ui(self):
        """Setup the expense tab UI"""
        layout = QVBoxLayout(self)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_btn = QPushButton("إضافة مصروف جديد")
        self.add_btn.clicked.connect(self.add_record)
        toolbar.addWidget(self.add_btn)
        
        self.edit_btn = QPushButton("تعديل")
        self.edit_btn.clicked.connect(self.edit_record)
        self.edit_btn.setEnabled(False)
        toolbar.addWidget(self.edit_btn)
        
        self.delete_btn = QPushButton("حذف")
        self.delete_btn.clicked.connect(self.delete_record)
        self.delete_btn.setEnabled(False)
        toolbar.addWidget(self.delete_btn)
        
        toolbar.addStretch()
        
        # Search controls
        self.search_label = QLabel("بحث:")
        toolbar.addWidget(self.search_label)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("ابحث في الوصف...")
        self.search_input.textChanged.connect(self.filter_data)
        toolbar.addWidget(self.search_input)
        
        self.category_filter = QComboBox()
        self.category_filter.addItem("جميع الفئات")
        self.category_filter.currentTextChanged.connect(self.filter_data)
        toolbar.addWidget(self.category_filter)
        
        layout.addLayout(toolbar)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "التاريخ", "الفئة", "الوصف", "المبلغ", "ID"
        ])
        
        # Set table properties
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # Date
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)  # ID
        
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.itemSelectionChanged.connect(self.on_selection_changed)
        layout.addWidget(self.table)
        
        # Summary
        summary_layout = QHBoxLayout()
        self.total_label = QLabel("إجمالي المصروفات: 0.00")
        summary_layout.addWidget(self.total_label)
        summary_layout.addStretch()
        layout.addLayout(summary_layout)
    
    def load_data(self):
        """Load expense data into the table"""
        try:
            expenses = self.expense_dao.get_all_expenses()
            self.populate_table(expenses)
            self.update_summary(expenses)
            self.load_categories()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل في تحميل البيانات: {str(e)}")
    
    def populate_table(self, expenses: list[Expense]):
        """Populate the table with expense data"""
        self.table.setRowCount(len(expenses))
        
        for row, expense in enumerate(expenses):
            # Date
            date_item = QTableWidgetItem(expense.date.strftime("%Y-%m-%d"))
            date_item.setData(Qt.UserRole, expense.id)
            self.table.setItem(row, 0, date_item)
            
            # Category
            self.table.setItem(row, 1, QTableWidgetItem(expense.category))
            
            # Description
            self.table.setItem(row, 2, QTableWidgetItem(expense.description))
            
            # Amount
            amount_item = QTableWidgetItem(f"{expense.amount:,.2f}")
            self.table.setItem(row, 4, amount_item)
            
            # ID (hidden)
            id_item = QTableWidgetItem(str(expense.id))
            self.table.setItem(row, 3, id_item)
    
    def update_summary(self, expenses: list[Expense]):
        """Update the summary information"""
        total = sum(expense.amount for expense in expenses)
        self.total_label.setText(f"إجمالي المصروفات: {total:,.2f}")
    
    def load_categories(self):
        """Load expense categories for filtering"""
        try:
            categories = self.expense_dao.get_categories()
            self.category_filter.clear()
            self.category_filter.addItem("جميع الفئات")
            self.category_filter.addItems(categories)
        except Exception as e:
            print(f"Failed to load categories: {e}")
    
    def on_selection_changed(self):
        """Handle table selection changes"""
        has_selection = len(self.table.selectedItems()) > 0
        self.edit_btn.setEnabled(has_selection)
        self.delete_btn.setEnabled(has_selection)
    
    def add_record(self):
        """Add a new expense record"""
        dialog = ExpenseDialog(self)
        if dialog.exec() == QDialog.Accepted:
            try:
                expense = dialog.get_expense()
                expense_id = self.expense_dao.add_expense(expense)
                expense.id = expense_id
                self.load_data()
                QMessageBox.information(self, "نجح", "تم إضافة المصروف بنجاح")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل في إضافة المصروف: {str(e)}")
    
    def edit_record(self):
        """Edit the selected expense record"""
        selected_rows = self.table.selectionModel().selectedRows()
        if not selected_rows:
            return
        
        row = selected_rows[0].row()
        expense_id = int(self.table.item(row, 4).text())
        
        try:
            expense = self.expense_dao.get_expense_by_id(expense_id)
            if expense:
                dialog = ExpenseDialog(self, expense)
                if dialog.exec() == QDialog.Accepted:
                    updated_expense = dialog.get_expense()
                    updated_expense.id = expense_id
                    if self.expense_dao.update_expense(updated_expense):
                        self.load_data()
                        QMessageBox.information(self, "نجح", "تم تحديث المصروف بنجاح")
                    else:
                        QMessageBox.critical(self, "خطأ", "فشل في تحديث المصروف")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل في تحميل المصروف: {str(e)}")
    
    def delete_record(self):
        """Delete the selected expense record"""
        selected_rows = self.table.selectionModel().selectedRows()
        if not selected_rows:
            return
        
        row = selected_rows[0].row()
        expense_id = int(self.table.item(row, 4).text())
        
        reply = QMessageBox.question(
            self, "تأكيد الحذف", 
            "هل أنت متأكد من حذف هذا المصروف؟",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                if self.expense_dao.delete_expense(expense_id):
                    self.load_data()
                    QMessageBox.information(self, "نجح", "تم حذف المصروف بنجاح")
                else:
                    QMessageBox.critical(self, "خطأ", "فشل في حذف المصروف")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل في حذف المصروف: {str(e)}")
    
    def filter_data(self):
        """Filter the table data based on search criteria"""
        search_text = self.search_input.text()
        category = self.category_filter.currentText()
        
        if category == "جميع الفئات":
            category = None
        
        try:
            expenses = self.expense_dao.get_all_expenses(
                search_text=search_text if search_text else None,
                category=category
            )
            self.populate_table(expenses)
            self.update_summary(expenses)
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل في تصفية البيانات: {str(e)}")

class ExpenseDialog(QDialog):
    def __init__(self, parent=None, expense: Expense = None):
        super().__init__(parent)
        self.expense = expense
        self.setup_ui()
        if expense:
            self.load_expense(expense)
    
    def setup_ui(self):
        """Setup the expense dialog UI"""
        self.setWindowTitle("مصروف جديد" if not self.expense else "تعديل المصروف")
        self.setModal(True)
        self.resize(400, 250)
        
        layout = QFormLayout(self)
        
        # Date
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        layout.addRow("التاريخ:", self.date_edit)
        
        # Category
        self.category_input = QLineEdit()
        layout.addRow("الفئة:", self.category_input)
        
        # Description
        self.description_input = QTextEdit()
        self.description_input.setMaximumHeight(80)
        layout.addRow("الوصف:", self.description_input)
        
        # Amount
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("0.00")
        layout.addRow("المبلغ:", self.amount_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.save_btn = QPushButton("حفظ")
        self.save_btn.clicked.connect(self.accept)
        button_layout.addWidget(self.save_btn)
        
        self.cancel_btn = QPushButton("إلغاء")
        self.cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(self.cancel_btn)
        
        layout.addRow(button_layout)
    
    def load_expense(self, expense: Expense):
        """Load expense data into the dialog"""
        self.date_edit.setDate(QDate(expense.date.year, expense.date.month, expense.date.day))
        self.category_input.setText(expense.category)
        self.description_input.setPlainText(expense.description)
        self.amount_input.setText(str(expense.amount))
    
    def get_expense(self) -> Expense:
        """Get expense data from the dialog"""
        return Expense(
            id=None,
            date=self.date_edit.date().toPython(),
            category=self.category_input.text().strip(),
            description=self.description_input.toPlainText().strip(),
            amount=Decimal(self.amount_input.text() or "0")
        )
