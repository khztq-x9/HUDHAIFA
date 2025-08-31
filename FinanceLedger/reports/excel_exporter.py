from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from decimal import Decimal
from datetime import datetime
import os

from models.models import MonthlySummary, FinancialReport

class ExcelExporter:
    @staticmethod
    def export_monthly_report(summary: MonthlySummary):
        """Export monthly report to Excel"""
        filename = f"monthly_report_{summary.year}_{summary.month:02d}.xlsx"
        
        wb = Workbook()
        ws = wb.active
        ws.title = f"{summary.month_name} {summary.year}"
        
        # Title
        ws['A1'] = f"التقرير الشهري - {summary.month_name} {summary.year}"
        ws.merge_cells('A1:B1')
        title_font = Font(size=16, bold=True)
        ws['A1'].font = title_font
        ws['A1'].alignment = Alignment(horizontal='center')
        
        # Summary table
        ws['A3'] = 'البند'
        ws['B3'] = 'المبلغ'
        
        ws['A4'] = 'إجمالي الإيرادات'
        ws['B4'] = float(summary.total_income)
        
        ws['B5'] = 'إجمالي المصروفات'
        ws['B5'] = float(summary.total_expense)
        
        ws['A6'] = 'صافي الربح'
        ws['B6'] = float(summary.net)
        
        ws['A7'] = 'نسبة التوفير'
        ws['B7'] = f"{summary.saving_ratio:.1f}%"
        
        # Style the table
        header_fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        for cell in ['A3', 'B3']:
            ws[cell].fill = header_fill
            ws[cell].font = Font(bold=True)
        
        # Set column widths
        ws.column_dimensions['A'].width = 20
        ws.column_dimensions['B'].width = 15
        
        wb.save(filename)
        return filename
    
    @staticmethod
    def export_range_report(report: FinancialReport):
        """Export date range report to Excel"""
        filename = f"range_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        wb = Workbook()
        
        # Summary sheet
        ws_summary = wb.active
        ws_summary.title = "الملخص"
        
        # Title
        ws_summary['A1'] = f"تقرير الفترة - {report.period}"
        ws_summary.merge_cells('A1:B1')
        title_font = Font(size=16, bold=True)
        ws_summary['A1'].font = title_font
        ws_summary['A1'].alignment = Alignment(horizontal='center')
        
        # Overall summary
        ws_summary['A3'] = 'البند'
        ws_summary['B3'] = 'المبلغ'
        
        ws_summary['A4'] = 'إجمالي الإيرادات'
        ws_summary['B4'] = float(report.total_income)
        
        ws_summary['A5'] = 'إجمالي المصروفات'
        ws_summary['B5'] = float(report.total_expense)
        
        ws_summary['A6'] = 'صافي الربح'
        ws_summary['B6'] = float(report.net)
        
        ws_summary['A7'] = 'نسبة التوفير'
        ws_summary['B7'] = f"{report.saving_ratio:.1f}%"
        
        # Style the summary table
        header_fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        for cell in ['A3', 'B3']:
            ws_summary[cell].fill = header_fill
            ws_summary[cell].font = Font(bold=True)
        
        # Monthly breakdown sheet
        ws_monthly = wb.create_sheet("التفصيل الشهري")
        
        # Headers
        headers = ['الشهر', 'الإيرادات', 'المصروفات', 'صافي الربح', 'نسبة التوفير']
        for col, header in enumerate(headers, 1):
            cell = ws_monthly.cell(row=1, column=col, value=header)
            cell.font = Font(bold=True)
            cell.fill = header_fill
        
        # Data
        for row, summary in enumerate(report.monthly_summaries, 2):
            ws_monthly.cell(row=row, column=1, value=f"{summary.month_name} {summary.year}")
            ws_monthly.cell(row=row, column=2, value=float(summary.total_income))
            ws_monthly.cell(row=row, column=3, value=float(summary.total_expense))
            ws_monthly.cell(row=row, column=4, value=float(summary.net))
            ws_monthly.cell(row=row, column=5, value=f"{summary.saving_ratio:.1f}%")
        
        # Set column widths
        for ws in [ws_summary, ws_monthly]:
            ws.column_dimensions['A'].width = 20
            ws.column_dimensions['B'].width = 15
            if ws == ws_monthly:
                ws.column_dimensions['C'].width = 15
                ws.column_dimensions['D'].width = 15
                ws.column_dimensions['E'].width = 15
        
        wb.save(filename)
        return filename
    
    @staticmethod
    def export_overall_report(report: FinancialReport):
        """Export overall report to Excel"""
        filename = f"overall_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        wb = Workbook()
        
        # Summary sheet
        ws_summary = wb.active
        ws_summary.title = "الملخص العام"
        
        # Title
        ws_summary['A1'] = "التقرير العام"
        ws_summary.merge_cells('A1:B1')
        title_font = Font(size=16, bold=True)
        ws_summary['A1'].font = title_font
        ws_summary['A1'].alignment = Alignment(horizontal='center')
        
        # Overall summary
        ws_summary['A3'] = 'البند'
        ws_summary['B3'] = 'المبلغ'
        
        ws_summary['A4'] = 'إجمالي الإيرادات'
        ws_summary['B4'] = float(report.total_income)
        
        ws_summary['A5'] = 'إجمالي المصروفات'
        ws_summary['B5'] = float(report.total_expense)
        
        ws_summary['A6'] = 'صافي الربح'
        ws_summary['B6'] = float(report.net)
        
        ws_summary['A7'] = 'نسبة التوفير'
        ws_summary['B7'] = f"{report.saving_ratio:.1f}%"
        
        # Style the summary table
        header_fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        for cell in ['A3', 'B3']:
            ws_summary[cell].font = Font(bold=True)
            ws_summary[cell].fill = header_fill
        
        # Monthly breakdown sheet
        ws_monthly = wb.create_sheet("التفصيل الشهري")
        
        # Headers
        headers = ['الشهر', 'الإيرادات', 'المصروفات', 'صافي الربح', 'نسبة التوفير']
        for col, header in enumerate(headers, 1):
            cell = ws_monthly.cell(row=1, column=col, value=header)
            cell.font = Font(bold=True)
            cell.fill = header_fill
        
        # Data
        for row, summary in enumerate(report.monthly_summaries, 2):
            ws_monthly.cell(row=row, column=1, value=f"{summary.month_name} {summary.year}")
            ws_monthly.cell(row=row, column=2, value=float(summary.total_income))
            ws_monthly.cell(row=row, column=3, value=float(summary.total_expense))
            ws_monthly.cell(row=row, column=4, value=float(summary.net))
            ws_monthly.cell(row=row, column=5, value=f"{summary.saving_ratio:.1f}%")
        
        # Set column widths
        for ws in [ws_summary, ws_monthly]:
            ws.column_dimensions['A'].width = 20
            ws.column_dimensions['B'].width = 15
            if ws == ws_monthly:
                ws.column_dimensions['C'].width = 15
                ws.column_dimensions['D'].width = 15
                ws.column_dimensions['E'].width = 15
        
        wb.save(filename)
        return filename
