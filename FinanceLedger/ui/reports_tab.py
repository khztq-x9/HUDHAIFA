from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget,
                               QTableWidgetItem, QPushButton, QLabel, QComboBox,
                               QDateEdit, QHeaderView, QTabWidget, QSplitter)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont
from decimal import Decimal
from datetime import date
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.dates as mdates

from dao.financial_service import FinancialService
from reports.pdf_exporter import PDFExporter
from reports.excel_exporter import ExcelExporter

class ReportsTab(QWidget):
    def __init__(self, financial_service: FinancialService):
        super().__init__()
        self.financial_service = financial_service
        self.setup_ui()
        self.load_data()
    
    def setup_ui(self):
        """Setup the reports tab UI"""
        layout = QVBoxLayout(self)
        
        # Controls
        controls_layout = QHBoxLayout()
        
        # Month/Year selector
        self.month_combo = QComboBox()
        months = [
            'يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو',
            'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'
        ]
        for i, month in enumerate(months, 1):
            self.month_combo.addItem(month, i)
        
        current_month = date.today().month
        self.month_combo.setCurrentIndex(current_month - 1)
        controls_layout.addWidget(QLabel("الشهر:"))
        controls_layout.addWidget(self.month_combo)
        
        # Year selector
        self.year_combo = QComboBox()
        current_year = date.today().year
        for year in range(current_year - 5, current_year + 2):
            self.year_combo.addItem(str(year), year)
        self.year_combo.setCurrentText(str(current_year))
        controls_layout.addWidget(QLabel("السنة:"))
        controls_layout.addWidget(self.year_combo)
        
        # Date range selectors
        self.from_date = QDateEdit()
        self.from_date.setDate(QDate.currentDate().addMonths(-1))
        self.from_date.setCalendarPopup(True)
        controls_layout.addWidget(QLabel("من:"))
        controls_layout.addWidget(self.from_date)
        
        self.to_date = QDateEdit()
        self.to_date.setDate(QDate.currentDate())
        self.to_date.setCalendarPopup(True)
        controls_layout.addWidget(QLabel("إلى:"))
        controls_layout.addWidget(self.to_date)
        
        # Refresh button
        self.refresh_btn = QPushButton("تحديث")
        self.refresh_btn.clicked.connect(self.load_data)
        controls_layout.addWidget(self.refresh_btn)
        
        controls_layout.addStretch()
        layout.addLayout(controls_layout)
        
        # Create tab widget for different report types
        self.report_tabs = QTabWidget()
        
        # Monthly report tab
        self.monthly_tab = QWidget()
        self.setup_monthly_tab()
        self.report_tabs.addTab(self.monthly_tab, "التقرير الشهري")
        
        # Range report tab
        self.range_tab = QWidget()
        self.setup_range_tab()
        self.report_tabs.addTab(self.range_tab, "تقرير الفترة")
        
        # Overall summary tab
        self.overall_tab = QWidget()
        self.setup_overall_tab()
        self.report_tabs.addTab(self.overall_tab, "الملخص العام")
        
        layout.addWidget(self.report_tabs)
        
        # Export buttons
        export_layout = QHBoxLayout()
        self.export_pdf_btn = QPushButton("تصدير PDF")
        self.export_pdf_btn.clicked.connect(self.export_pdf)
        export_layout.addWidget(self.export_pdf_btn)
        
        self.export_excel_btn = QPushButton("تصدير Excel")
        self.export_excel_btn.clicked.connect(self.export_excel)
        export_layout.addWidget(self.export_excel_btn)
        
        export_layout.addStretch()
        layout.addLayout(export_layout)
    
    def setup_monthly_tab(self):
        """Setup the monthly report tab"""
        layout = QVBoxLayout(self.monthly_tab)
        
        # Summary
        self.monthly_summary_label = QLabel()
        layout.addWidget(self.monthly_summary_label)
        
        # Chart
        self.monthly_chart = self.create_chart()
        layout.addWidget(self.monthly_chart)
    
    def setup_range_tab(self):
        """Setup the date range report tab"""
        layout = QVBoxLayout(self.range_tab)
        
        # Summary
        self.range_summary_label = QLabel()
        layout.addWidget(self.range_summary_label)
        
        # Chart
        self.range_chart = self.create_chart()
        layout.addWidget(self.range_chart)
    
    def setup_overall_tab(self):
        """Setup the overall summary tab"""
        layout = QVBoxLayout(self.overall_tab)
        
        # Summary
        self.overall_summary_label = QLabel()
        layout.addWidget(self.overall_summary_label)
        
        # Chart
        self.overall_chart = self.create_chart()
        layout.addWidget(self.overall_chart)
    
    def create_chart(self):
        """Create a matplotlib chart widget"""
        fig = Figure(figsize=(8, 4))
        canvas = FigureCanvas(fig)
        return canvas
    
    def load_data(self):
        """Load report data"""
        try:
            # Load monthly data
            year = int(self.year_combo.currentText())
            month = self.month_combo.currentData()
            monthly_summary = self.financial_service.get_monthly_summary(year, month)
            self.update_monthly_summary(monthly_summary)
            
            # Load range data
            from_date = self.from_date.date().toPython()
            to_date = self.to_date.date().toPython()
            range_report = self.financial_service.get_date_range_summary(from_date, to_date)
            self.update_range_summary(range_report)
            
            # Load overall data
            overall_report = self.financial_service.get_overall_summary()
            self.update_overall_summary(overall_report)
            
        except Exception as e:
            print(f"Failed to load report data: {e}")
    
    def update_monthly_summary(self, summary):
        """Update monthly summary display"""
        text = f"""
        <h3>التقرير الشهري - {summary.month_name} {summary.year}</h3>
        <p><strong>إجمالي الإيرادات:</strong> {summary.total_income:,.2f}</p>
        <p><strong>إجمالي المصروفات:</strong> {summary.total_expense:,.2f}</p>
        <p><strong>صافي الربح:</strong> {summary.net:,.2f}</p>
        <p><strong>نسبة التوفير:</strong> {summary.saving_ratio:.1f}%</p>
        """
        self.monthly_summary_label.setText(text)
        
        # Update chart
        self.update_monthly_chart(summary)
    
    def update_range_summary(self, report):
        """Update date range summary display"""
        text = f"""
        <h3>تقرير الفترة</h3>
        <p><strong>الفترة:</strong> {report.period}</p>
        <p><strong>إجمالي الإيرادات:</strong> {report.total_income:,.2f}</p>
        <p><strong>إجمالي المصروفات:</strong> {report.total_expense:,.2f}</p>
        <p><strong>صافي الربح:</strong> {report.net:,.2f}</p>
        <p><strong>نسبة التوفير:</strong> {report.saving_ratio:.1f}%</p>
        """
        self.range_summary_label.setText(text)
        
        # Update chart
        self.update_range_chart(report)
    
    def update_overall_summary(self, report):
        """Update overall summary display"""
        text = f"""
        <h3>الملخص العام</h3>
        <p><strong>إجمالي الإيرادات:</strong> {report.total_income:,.2f}</p>
        <p><strong>إجمالي المصروفات:</strong> {report.total_expense:,.2f}</p>
        <p><strong>صافي الربح:</strong> {report.net:,.2f}</p>
        <p><strong>نسبة التوفير:</strong> {report.saving_ratio:.1f}%</p>
        """
        self.overall_summary_label.setText(text)
        
        # Update chart
        self.update_overall_chart(report)
    
    def update_monthly_chart(self, summary):
        """Update monthly chart"""
        canvas = self.monthly_chart
        fig = canvas.figure
        fig.clear()
        
        ax = fig.add_subplot(111)
        categories = ['الإيرادات', 'المصروفات']
        values = [float(summary.total_income), float(summary.total_expense)]
        colors = ['green', 'red']
        
        bars = ax.bar(categories, values, color=colors)
        ax.set_title(f'الإيرادات vs المصروفات - {summary.month_name} {summary.year}')
        ax.set_ylabel('المبلغ')
        
        # Add value labels on bars
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{value:,.0f}', ha='center', va='bottom')
        
        canvas.draw()
    
    def update_range_chart(self, report):
        """Update date range chart"""
        canvas = self.range_chart
        fig = canvas.figure
        fig.clear()
        
        ax = fig.add_subplot(111)
        months = [f"{ms.year}-{ms.month:02d}" for ms in report.monthly_summaries]
        incomes = [float(ms.total_income) for ms in report.monthly_summaries]
        expenses = [float(ms.total_expense) for ms in report.monthly_summaries]
        
        x = range(len(months))
        width = 0.35
        
        ax.bar([i - width/2 for i in x], incomes, width, label='الإيرادات', color='green')
        ax.bar([i + width/2 for i in x], expenses, width, label='المصروفات', color='red')
        
        ax.set_xlabel('الشهر')
        ax.set_ylabel('المبلغ')
        ax.set_title('الإيرادات vs المصروفات - الفترة المحددة')
        ax.set_xticks(x)
        ax.set_xticklabels(months, rotation=45)
        ax.legend()
        
        canvas.draw()
    
    def update_overall_chart(self, report):
        """Update overall chart"""
        canvas = self.overall_chart
        fig = canvas.figure
        fig.clear()
        
        ax = fig.add_subplot(111)
        months = [f"{ms.year}-{ms.month:02d}" for ms in report.monthly_summaries]
        incomes = [float(ms.total_income) for ms in report.monthly_summaries]
        expenses = [float(ms.total_expense) for ms in report.monthly_summaries]
        
        x = range(len(months))
        width = 0.35
        
        ax.bar([i - width/2 for i in x], incomes, width, label='الإيرادات', color='green')
        ax.bar([i + width/2 for i in x], expenses, width, label='المصروفات', color='red')
        
        ax.set_xlabel('الشهر')
        ax.set_ylabel('المبلغ')
        ax.set_title('الإيرادات vs المصروفات - آخر 12 شهر')
        ax.set_xticks(x)
        ax.set_xticklabels(months, rotation=45)
        ax.legend()
        
        canvas.draw()
    
    def export_pdf(self):
        """Export current report to PDF"""
        try:
            current_tab = self.report_tabs.currentWidget()
            if current_tab == self.monthly_tab:
                year = int(self.year_combo.currentText())
                month = self.month_combo.currentData()
                summary = self.financial_service.get_monthly_summary(year, month)
                PDFExporter.export_monthly_report(summary)
            elif current_tab == self.range_tab:
                from_date = self.from_date.date().toPython()
                to_date = self.to_date.date().toPython()
                report = self.financial_service.get_date_range_summary(from_date, to_date)
                PDFExporter.export_range_report(report)
            elif current_tab == self.overall_tab:
                report = self.financial_service.get_overall_summary()
                PDFExporter.export_overall_report(report)
        except Exception as e:
            print(f"Failed to export PDF: {e}")
    
    def export_excel(self):
        """Export current report to Excel"""
        try:
            current_tab = self.report_tabs.currentWidget()
            if current_tab == self.monthly_tab:
                year = int(self.year_combo.currentText())
                month = self.month_combo.currentData()
                summary = self.financial_service.get_monthly_summary(year, month)
                ExcelExporter.export_monthly_report(summary)
            elif current_tab == self.range_tab:
                from_date = self.from_date.date().toPython()
                to_date = self.to_date.date().toPython()
                report = self.financial_service.get_date_range_summary(from_date, to_date)
                ExcelExporter.export_range_report(report)
            elif current_tab == self.overall_tab:
                report = self.financial_service.get_overall_summary()
                ExcelExporter.export_overall_report(report)
        except Exception as e:
            print(f"Failed to export Excel: {e}")
