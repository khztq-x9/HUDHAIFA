from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
                               QPushButton, QLabel, QLineEdit, QFileDialog,
                               QSpinBox, QMessageBox, QGroupBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
import os

from dao.settings_dao import SettingsDAO

class SettingsTab(QWidget):
    def __init__(self, settings_dao: SettingsDAO):
        super().__init__()
        self.settings_dao = settings_dao
        self.setup_ui()
        self.load_settings()
    
    def setup_ui(self):
        """Setup the settings tab UI"""
        layout = QVBoxLayout(self)
        
        # Organization settings group
        org_group = QGroupBox("إعدادات المؤسسة")
        org_layout = QFormLayout(org_group)
        
        self.org_name_input = QLineEdit()
        org_layout.addRow("اسم المؤسسة/الشخص:", self.org_name_input)
        
        self.logo_path_input = QLineEdit()
        self.logo_path_input.setReadOnly(True)
        logo_layout = QHBoxLayout()
        logo_layout.addWidget(self.logo_path_input)
        
        self.browse_logo_btn = QPushButton("تصفح...")
        self.browse_logo_btn.clicked.connect(self.browse_logo)
        logo_layout.addWidget(self.browse_logo_btn)
        
        org_layout.addRow("مسار الشعار:", logo_layout)
        layout.addWidget(org_group)
        
        # Financial settings group
        finance_group = QGroupBox("الإعدادات المالية")
        finance_layout = QFormLayout(finance_group)
        
        self.currency_input = QLineEdit()
        self.currency_input.setPlaceholderText("ر.س")
        finance_layout.addRow("رمز العملة:", self.currency_input)
        layout.addWidget(finance_group)
        
        # Backup settings group
        backup_group = QGroupBox("إعدادات النسخ الاحتياطي")
        backup_layout = QFormLayout(backup_group)
        
        self.backup_path_input = QLineEdit()
        self.backup_path_input.setReadOnly(True)
        backup_path_layout = QHBoxLayout()
        backup_path_layout.addWidget(self.backup_path_input)
        
        self.browse_backup_btn = QPushButton("تصفح...")
        self.browse_backup_btn.clicked.connect(self.browse_backup_path)
        backup_path_layout.addWidget(self.browse_backup_btn)
        
        backup_layout.addRow("مسار النسخ الاحتياطي:", backup_path_layout)
        
        self.backup_interval_input = QSpinBox()
        self.backup_interval_input.setRange(1, 1440)  # 1 minute to 24 hours
        self.backup_interval_input.setSuffix(" دقيقة")
        backup_layout.addRow("فترة النسخ الاحتياطي التلقائي:", self.backup_interval_input)
        layout.addWidget(backup_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.save_btn = QPushButton("حفظ الإعدادات")
        self.save_btn.clicked.connect(self.save_settings)
        button_layout.addWidget(self.save_btn)
        
        self.reset_btn = QPushButton("إعادة تعيين")
        self.reset_btn.clicked.connect(self.reset_settings)
        button_layout.addWidget(self.reset_btn)
        
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        # Add stretch to push everything to the top
        layout.addStretch()
    
    def load_settings(self):
        """Load current settings"""
        try:
            # Organization settings
            org_name = self.settings_dao.get_setting('organization_name')
            if org_name:
                self.org_name_input.setText(org_name)
            
            logo_path = self.settings_dao.get_setting('logo_path')
            if logo_path:
                self.logo_path_input.setText(logo_path)
            
            # Financial settings
            currency = self.settings_dao.get_setting('currency_symbol')
            if currency:
                self.currency_input.setText(currency)
            
            # Backup settings
            backup_path = self.settings_dao.get_setting('backup_path')
            if backup_path:
                self.backup_path_input.setText(backup_path)
            
            backup_interval = self.settings_dao.get_setting('auto_backup_interval')
            if backup_interval:
                self.backup_interval_input.setValue(int(backup_interval))
            
        except Exception as e:
            QMessageBox.warning(self, "تحذير", f"فشل في تحميل الإعدادات: {str(e)}")
    
    def save_settings(self):
        """Save current settings"""
        try:
            # Organization settings
            self.settings_dao.set_setting('organization_name', self.org_name_input.text().strip())
            
            logo_path = self.logo_path_input.text().strip()
            if logo_path:
                self.settings_dao.set_setting('logo_path', logo_path)
            
            # Financial settings
            currency = self.currency_input.text().strip()
            if currency:
                self.settings_dao.set_setting('currency_symbol', currency)
            
            # Backup settings
            backup_path = self.backup_path_input.text().strip()
            if backup_path:
                self.settings_dao.set_setting('backup_path', backup_path)
            
            self.settings_dao.set_setting('auto_backup_interval', str(self.backup_interval_input.value()))
            
            QMessageBox.information(self, "نجح", "تم حفظ الإعدادات بنجاح")
            
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"فشل في حفظ الإعدادات: {str(e)}")
    
    def reset_settings(self):
        """Reset settings to defaults"""
        reply = QMessageBox.question(
            self, "تأكيد إعادة التعيين", 
            "هل أنت متأكد من إعادة تعيين جميع الإعدادات؟",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                # Reset to defaults
                self.org_name_input.setText("شركة المالية")
                self.logo_path_input.clear()
                self.currency_input.setText("ر.س")
                self.backup_path_input.setText("./backups")
                self.backup_interval_input.setValue(30)
                
                QMessageBox.information(self, "نجح", "تم إعادة تعيين الإعدادات")
                
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل في إعادة تعيين الإعدادات: {str(e)}")
    
    def browse_logo(self):
        """Browse for logo file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "اختر ملف الشعار", "", 
            "ملفات الصور (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        
        if file_path:
            self.logo_path_input.setText(file_path)
    
    def browse_backup_path(self):
        """Browse for backup directory"""
        dir_path = QFileDialog.getExistingDirectory(
            self, "اختر مجلد النسخ الاحتياطي"
        )
        
        if dir_path:
            self.backup_path_input.setText(dir_path)
