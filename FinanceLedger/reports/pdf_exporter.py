from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_RIGHT, TA_CENTER
from decimal import Decimal
from datetime import datetime
import os

from models.models import MonthlySummary, FinancialReport
from dao.settings_dao import SettingsDAO

class PDFExporter:
    @staticmethod
    def export_monthly_report(summary: MonthlySummary, settings_dao: SettingsDAO = None):
        """Export monthly report to PDF"""
        filename = f"monthly_report_{summary.year}_{summary.month:02d}.pdf"
        
        doc = SimpleDocTemplate(filename, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=getSampleStyleSheet()['Title'],
            alignment=TA_CENTER,
            fontSize=18,
            spaceAfter=30
        )
        story.append(Paragraph(f"التقرير الشهري - {summary.month_name} {summary.year}", title_style))
        story.append(Spacer(1, 12))
        
        # Summary table
        data = [
            ['البند', 'المبلغ'],
            ['إجمالي الإيرادات', f"{summary.total_income:,.2f}"],
            ['إجمالي المصروفات', f"{summary.total_expense:,.2f}"],
            ['صافي الربح', f"{summary.net:,.2f}"],
            ['نسبة التوفير', f"{summary.saving_ratio:.1f}%"]
        ]
        
        table = Table(data, colWidths=[3*inch, 2*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(table)
        story.append(Spacer(1, 20))
        
        # Footer
        footer_style = ParagraphStyle(
            'Footer',
            parent=getSampleStyleSheet()['Normal'],
            alignment=TA_CENTER,
            fontSize=10,
            textColor=colors.grey
        )
        story.append(Paragraph(f"تم إنشاء التقرير في {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", footer_style))
        
        doc.build(story)
        return filename
    
    @staticmethod
    def export_range_report(report: FinancialReport, settings_dao: SettingsDAO = None):
        """Export date range report to PDF"""
        filename = f"range_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        
        doc = SimpleDocTemplate(filename, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=getSampleStyleSheet()['Title'],
            alignment=TA_CENTER,
            fontSize=18,
            spaceAfter=30
        )
        story.append(Paragraph(f"تقرير الفترة - {report.period}", title_style))
        story.append(Spacer(1, 12))
        
        # Overall summary
        summary_data = [
            ['البند', 'المبلغ'],
            ['إجمالي الإيرادات', f"{report.total_income:,.2f}"],
            ['إجمالي المصروفات', f"{report.total_expense:,.2f}"],
            ['صافي الربح', f"{report.net:,.2f}"],
            ['نسبة التوفير', f"{report.saving_ratio:.1f}%"]
        ]
        
        summary_table = Table(summary_data, colWidths=[3*inch, 2*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(summary_table)
        story.append(Spacer(1, 20))
        
        # Monthly breakdown
        story.append(Paragraph("التفصيل الشهري:", getSampleStyleSheet()['Heading2']))
        story.append(Spacer(1, 12))
        
        monthly_data = [['الشهر', 'الإيرادات', 'المصروفات', 'صافي الربح', 'نسبة التوفير']]
        for summary in report.monthly_summaries:
            monthly_data.append([
                f"{summary.month_name} {summary.year}",
                f"{summary.total_income:,.2f}",
                f"{summary.total_expense:,.2f}",
                f"{summary.net:,.2f}",
                f"{summary.saving_ratio:.1f}%"
            ])
        
        monthly_table = Table(monthly_data, colWidths=[1.5*inch, 1.2*inch, 1.2*inch, 1.2*inch, 1.2*inch])
        monthly_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(monthly_table)
        story.append(Spacer(1, 20))
        
        # Footer
        footer_style = ParagraphStyle(
            'Footer',
            parent=getSampleStyleSheet()['Normal'],
            alignment=TA_CENTER,
            fontSize=10,
            textColor=colors.grey
        )
        story.append(Paragraph(f"تم إنشاء التقرير في {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", footer_style))
        
        doc.build(story)
        return filename
    
    @staticmethod
    def export_overall_report(report: FinancialReport, settings_dao: SettingsDAO = None):
        """Export overall report to PDF"""
        filename = f"overall_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        
        doc = SimpleDocTemplate(filename, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=getSampleStyleSheet()['Title'],
            alignment=TA_CENTER,
            fontSize=18,
            spaceAfter=30
        )
        story.append(Paragraph("التقرير العام", title_style))
        story.append(Spacer(1, 12))
        
        # Overall summary
        summary_data = [
            ['البند', 'المبلغ'],
            ['إجمالي الإيرادات', f"{report.total_income:,.2f}"],
            ['إجمالي المصروفات', f"{report.total_expense:,.2f}"],
            ['صافي الربح', f"{report.net:,.2f}"],
            ['نسبة التوفير', f"{report.saving_ratio:.1f}%"]
        ]
        
        summary_table = Table(summary_data, colWidths=[3*inch, 2*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(summary_table)
        story.append(Spacer(1, 20))
        
        # Monthly breakdown
        story.append(Paragraph("التفصيل الشهري:", getSampleStyleSheet()['Heading2']))
        story.append(Spacer(1, 12))
        
        monthly_data = [['الشهر', 'الإيرادات', 'المصروفات', 'صافي الربح', 'نسبة التوفير']]
        for summary in report.monthly_summaries:
            monthly_data.append([
                f"{summary.month_name} {summary.year}",
                f"{summary.total_income:,.2f}",
                f"{summary.total_expense:,.2f}",
                f"{summary.net:,.2f}",
                f"{summary.saving_ratio:.1f}%"
            ])
        
        monthly_table = Table(monthly_data, colWidths=[1.5*inch, 1.2*inch, 1.2*inch, 1.2*inch, 1.2*inch])
        monthly_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(monthly_table)
        story.append(Spacer(1, 20))
        
        # Footer
        footer_style = ParagraphStyle(
            'Footer',
            parent=getSampleStyleSheet()['Normal'],
            alignment=TA_CENTER,
            fontSize=10,
            textColor=colors.grey
        )
        story.append(Paragraph(f"تم إنشاء التقرير في {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", footer_style))
        
        doc.build(story)
        return filename
