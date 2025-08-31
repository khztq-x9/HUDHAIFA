from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget,
                               QTableWidgetItem, QPushButton, QLabel, QLineEdit,
                               QComboBox, QDateEdit, QMessageBox, QHeaderView,
                               QDialog, QFormLayout, QSpinBox, QTextEdit)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont
from decimal import Decimal, InvalidOperation
from datetime import date
from typing import Optional

from models.models import Income
from dao.income_dao import IncomeDAO
from dao.financial_service import FinancialService

class IncomeTab(QWidget):
    def __init__(self, income_dao: IncomeDAO, financial_service: FinancialService):
        super().__init__()
        self.income_dao = income_dao
        self.financial_service = financial_service
        self.current_income = None
        self.setup_ui()
        self.load_data()
    
    def setup_ui(self):
        """Setup the income tab UI"""
        layout = QVBoxLayout(self)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_btn = QPushButton("إضافة إيراد جديد")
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
        self.search_input.setPlaceholderText("ابحث في المصدر أو الوصف...")
        self.search_input.textChanged.connect(self.filter_data)
        toolbar.addWidget(self.search_input)
        
        self.category_filter = QComboBox()
        self.category_filter.addItem("جميع الفئات")
        self.category_filter.currentTextChanged.connect(self.filter_data)
        toolbar.addWidget(self.category_filter)
        
        layout.addLayout(toolbar)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "التاريخ", "المصدر", "الفئة", "الوصف", "المبلغ", "ID"
        ])
        
        # Set table properties
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # Date
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)  # ID
        
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.itemSelectionChanged.connect(self.on_selection_changed)
        layout.addWidget(self.table)
        
        # Summary
        summary_layout = QHBoxLayout()
        self.total_label = QLabel("إجمالي الإيرادات: 0.00")
        summary_layout.addWidget(self.total_label)
        summary_layout.addStretch()
        layout.addLayout(summary_layout)
    
    def load_data(self):
        """Load income data into the table"""
        try:
            incomes = self.income_dao.get_all_incomes()
            self.populate_table(incomes)
            self.update_summary(incomes)
            self.load_categories()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل في تحميل البيانات: {str(e)}")
    
    def populate_table(self, incomes: list[Income]):
        """Populate the table with income data"""
        self.table.setRowCount(len(incomes))
        
        for row, income in enumerate(incomes):
            # Date
            date_item = QTableWidgetItem(income.date.strftime("%Y-%m-%d"))
            date_item.setData(Qt.UserRole, income.id)
            self.table.setItem(row, 0, date_item)
            
            # Source
            self.table.setItem(row, 1, QTableWidgetItem(income.source))
            
            # Category
            self.table.setItem(row, 2, QTableWidgetItem(income.category))
            
            # Description
            self.table.setItem(row, 3, QTableWidgetItem(income.description))
            
            # Amount
            amount_item = QTableWidgetItem(f"{income.amount:,.2f}")
            self.table.setItem(row, 4, amount_item)
            
            # ID (hidden)
            id_item = QTableWidgetItem(str(income.id))
            self.table.setItem(row, 5, id_item)
    
    def update_summary(self, incomes: list[Income]):
        """Update the summary information"""
        total = sum(income.amount for income in incomes)
        self.total_label.setText(f"إجمالي الإيرادات: {total:,.2f}")
    
    def load_categories(self):
        """Load income categories for filtering"""
        try:
            categories = self.income_dao.get_categories()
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
        """Add a new income record"""
        dialog = IncomeDialog(self)
        if dialog.exec() == QDialog.Accepted:
            try:
                income = dialog.get_income()
                income_id = self.income_dao.add_income(income)
                income.id = income_id
                self.load_data()
                QMessageBox.information(self, "نجح", "تم إضافة الإيراد بنجاح")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل في إضافة الإيراد: {str(e)}")
    
    def edit_record(self):
        """Edit the selected income record"""
        selected_rows = self.table.selectionModel().selectedRows()
        if not selected_rows:
            return
        
        row = selected_rows[0].row()
        income_id = int(self.table.item(row, 5).text())
        
        try:
            income = self.income_dao.get_income_by_id(income_id)
            if income:
                dialog = IncomeDialog(self, income)
                if dialog.exec() == QDialog.Accepted:
                    updated_income = dialog.get_income()
                    updated_income.id = income_id
                    if self.income_dao.update_income(updated_income):
                        self.load_data()
                        QMessageBox.information(self, "نجح", "تم تحديث الإيراد بنجاح")
                    else:
                        QMessageBox.critical(self, "خطأ", "فشل في تحديث الإيراد")
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل في تحميل الإيراد: {str(e)}")
    
    def delete_record(self):
        """Delete the selected income record"""
        selected_rows = self.table.selectionModel().selectedRows()
        if not selected_rows:
            return
        
        row = selected_rows[0].row()
        income_id = int(self.table.item(row, 5).text())
        
        reply = QMessageBox.question(
            self, "تأكيد الحذف", 
            "هل أنت متأكد من حذف هذا الإيراد؟",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                if self.income_dao.delete_income(income_id):
                    self.load_data()
                    QMessageBox.information(self, "نجح", "تم حذف الإيراد بنجاح")
                else:
                    QMessageBox.critical(self, "خطأ", "فشل في حذف الإيراد")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل في حذف الإيراد: {str(e)}")
    
    def filter_data(self):
        """Filter the table data based on search criteria"""
        search_text = self.search_input.text()
        category = self.category_filter.currentText()
        
        if category == "جميع الفئات":
            category = None
        
        try:
            incomes = self.income_dao.get_all_incomes(
                search_text=search_text if search_text else None,
                category=category
            )
            self.populate_table(incomes)
            self.update_summary(incomes)
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل في تصفية البيانات: {str(e)}")

class IncomeDialog(QDialog):
    def __init__(self, parent=None, income: Income = None):
        super().__init__(parent)
        self.income = income
        self.setup_ui()
        if income:
            self.load_income(income)
    
    def setup_ui(self):
        """Setup the income dialog UI"""
        self.setWindowTitle("إيراد جديد" if not self.income else "تعديل الإيراد")
        self.setModal(True)
        self.resize(400, 300)
        
        layout = QFormLayout(self)
        
        # Date
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        layout.addRow("التاريخ:", self.date_edit)
        
        # Source
        self.source_input = QLineEdit()
        layout.addRow("المصدر:", self.source_input)
        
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
    
    def load_income(self, income: Income):
        """Load income data into the dialog"""
        self.date_edit.setDate(QDate(income.date.year, income.date.month, income.date.day))
        self.source_input.setText(income.source)
        self.category_input.setText(income.category)
        self.description_input.setPlainText(income.description)
        self.amount_input.setText(str(income.amount))
    
    def get_income(self) -> Income:
        """Get income data from the dialog"""
        return Income(
            id=None,
            date=self.date_edit.date().toPython(),
            source=self.source_input.text().strip(),
            category=self.category_input.text().strip(),
            description=self.description_input.toPlainText().strip(),
            amount=Decimal(self.amount_input.text() or "0")
        )
