# دليل التثبيت - Installation Guide

## متطلبات النظام

### متطلبات الأجهزة
- **المعالج**: Intel Core i3 أو AMD Ryzen 3 أو أحدث
- **الذاكرة**: 4 GB RAM (كحد أدنى)، 8 GB (موصى به)
- **التخزين**: 100 MB مساحة خالية
- **نظام التشغيل**: Windows 10/11 (64-bit)

### متطلبات البرامج
- **Python**: الإصدار 3.11 أو أحدث
- **Git**: (اختياري) لنسخ المشروع

## خطوات التثبيت

### الخطوة 1: تثبيت Python

1. **تحميل Python**:
   - اذهب إلى [python.org](https://www.python.org/downloads/)
   - اختر "Download Python 3.11.x"
   - اختر "Windows installer (64-bit)"

2. **تثبيت Python**:
   - شغل ملف التثبيت
   - **مهم**: ضع علامة على "Add Python to PATH"
   - اختر "Install Now"
   - انتظر حتى يكتمل التثبيت

3. **التحقق من التثبيت**:
   - افتح موجه الأوامر (Command Prompt)
   - اكتب: `python --version`
   - يجب أن ترى: `Python 3.11.x`

### الخطوة 2: نسخ المشروع

#### الطريقة الأولى: استخدام Git
```bash
git clone <repository-url>
cd FinanceLedger
```

#### الطريقة الثانية: النسخ اليدوي
1. انسخ مجلد `FinanceLedger` إلى `C:\Projects\` (أو أي مكان تفضله)
2. افتح موجه الأوامر في مجلد المشروع

### الخطوة 3: تثبيت المتطلبات

1. **تأكد من وجودك في مجلد المشروع**:
   ```bash
   cd C:\Projects\FinanceLedger
   ```

2. **تثبيت المتطلبات**:
   ```bash
   pip install -r requirements.txt
   ```

3. **التحقق من التثبيت**:
   ```bash
   python -c "import PySide6; print('PySide6 installed successfully')"
   ```

### الخطوة 4: تشغيل التطبيق

#### الطريقة الأولى: التشغيل المباشر
```bash
python main.py
```

#### الطريقة الثانية: استخدام سكريبت التشغيل
```bash
python run.py
```

## حل مشاكل التثبيت

### مشكلة: "python is not recognized"
**الحل**: إعادة تشغيل موجه الأوامر أو إعادة تشغيل النظام

### مشكلة: "pip is not recognized"
**الحل**: إعادة تثبيت Python مع تحديد "Add Python to PATH"

### مشكلة: "Microsoft Visual C++ 14.0 is required"
**الحل**: تثبيت Microsoft Build Tools
```bash
pip install --upgrade setuptools wheel
```

### مشكلة: "Permission denied"
**الحل**: تشغيل موجه الأوامر كمسؤول (Run as Administrator)

### مشكلة: "ModuleNotFoundError: No module named 'PySide6'"
**الحل**: إعادة تثبيت المتطلبات
```bash
pip uninstall PySide6
pip install PySide6==6.6.1
```

## اختبار التثبيت

### 1. اختبار الوحدات
```bash
python -m tests.test_calculations
```

### 2. اختبار قاعدة البيانات
```bash
python -c "
from models.database import DatabaseManager
db = DatabaseManager(':memory:')
print('Database test successful')
"
```

### 3. اختبار واجهة المستخدم
```bash
python -c "
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
app = QApplication([])
app.setLayoutDirection(Qt.RightToLeft)
print('UI test successful')
"
```

## التحديثات

### تحديث Python
1. اذهب إلى [python.org](https://www.python.org/downloads/)
2. حمل أحدث إصدار
3. أعد التثبيت

### تحديث المتطلبات
```bash
pip install --upgrade -r requirements.txt
```

### تحديث المشروع
```bash
git pull origin main
# أو انسخ الملفات الجديدة يدوياً
```

## إزالة التثبيت

### إزالة Python
1. افتح "إعدادات" → "تطبيقات"
2. ابحث عن "Python"
3. اضغط "إزالة"

### إزالة المشروع
1. احذف مجلد `FinanceLedger`
2. احذف قاعدة البيانات `finance.db` (إذا كنت تريد)

### إزالة المتطلبات
```bash
pip uninstall PySide6 reportlab openpyxl pandas matplotlib
```

## الدعم

### في حالة وجود مشاكل
1. تحقق من رسائل الخطأ
2. تأكد من تثبيت Python بشكل صحيح
3. تأكد من وجود مساحة كافية على القرص
4. تحقق من إعدادات الحماية في Windows

### معلومات مفيدة
- **إصدار Python**: `python --version`
- **إصدار pip**: `pip --version`
- **المكتبات المثبتة**: `pip list`
- **مسار Python**: `where python`

### روابط مفيدة
- [Python Downloads](https://www.python.org/downloads/)
- [PySide6 Documentation](https://doc.qt.io/qtforpython/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
