# StudentHub - منصة تعليمية ومجتمعية

StudentHub is a bilingual (Arabic/English) educational and community platform for Science College students.

## Features / المميزات

- ✅ Bilingual interface (Arabic/English) / واجهة ثنائية اللغة
- ✅ User registration and authentication / تسجيل ودخول آمن
- ✅ Protected admin account / حساب إداري محمي
- ✅ Video management (YouTube & uploads) / إدارة الفيديوهات
- ✅ File upload/download system / نظام الملفات
- ✅ Community forum / منتدى مجتمعي
- ✅ Premium membership / عضوية مميزة
- ✅ Manual payment requests / طلبات دفع يدوي
- ✅ Admin dashboard / لوحة تحكم إدارية
- ✅ Search functionality / نظام بحث
- ✅ Responsive design / تصميم متجاوب
- ✅ CSV export / تصدير CSV

## Technologies / التقنيات

- **Backend**: Python Flask
- **Database**: SQLite (dev) / PostgreSQL (production)
- **ORM**: SQLAlchemy
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF
- **Frontend**: HTML5, Tailwind CSS, Vanilla JS
- **Security**: CSRF protection, password hashing (Werkzeug)

## Installation / التثبيت

### 1. Clone the repository / استنساخ المشروع

```bash
git clone <repository-url>
cd studenthub
```

### 2. Create virtual environment (optional) / إنشاء بيئة افتراضية

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows
```

### 3. Install dependencies / تثبيت المكتبات

```bash
pip install -r requirements.txt
```

### 4. Initialize database / تهيئة قاعدة البيانات

```bash
python seed.py
```

This will create:
- Database tables / جداول قاعدة البيانات
- Admin account (admin@studenthub.com/admin123) / حساب الإداري
- Sample data (users, videos, files, posts) / بيانات تجريبية

### 5. Run the application / تشغيل التطبيق

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Default Accounts / الحسابات الافتراضية

### Admin / الإداري
- **Email**: admin@studenthub.com
- **Password**: admin123
- **Note**: This account is protected and cannot be deleted / محمي من الحذف

### Test Users / مستخدمين تجريبيين
- **Email**: ahmed@test.com | **Password**: 123456
- **Email**: fatima@test.com | **Password**: 123456
- **Email**: mohamed@test.com | **Password**: 123456

## Project Structure / بنية المشروع

```
studenthub/
├── app.py                  # Main Flask application / التطبيق الرئيسي
├── config.py              # Configuration / الإعدادات
├── models.py              # Database models / نماذج قاعدة البيانات
├── forms.py               # WTForms / النماذج
├── translations.py        # Bilingual translations / الترجمات
├── seed.py                # Database seeding / البيانات التجريبية
├── requirements.txt       # Python dependencies / المكتبات
├── templates/             # Jinja2 templates / القوالب
│   ├── base.html         # Base template / القالب الأساسي
│   ├── index.html        # Home page / الصفحة الرئيسية
│   ├── login.html        # Login page / تسجيل الدخول
│   ├── register.html     # Registration / التسجيل
│   ├── dashboard.html    # User dashboard / لوحة المستخدم
│   ├── videos.html       # Videos list / قائمة الفيديوهات
│   ├── files.html        # Files list / قائمة الملفات
│   ├── community.html    # Forum / المنتدى
│   ├── premium.html      # Premium page / الصفحة المميزة
│   ├── search.html       # Search results / نتائج البحث
│   ├── admin/            # Admin templates / قوالب الإدارة
│   └── errors/           # Error pages / صفحات الأخطاء
└── static/               # Static files / الملفات الساكنة
    ├── css/             # CSS files
    ├── js/              # JavaScript files
    └── uploads/         # User uploads / الملفات المرفوعة
        ├── videos/      # Video files
        ├── files/       # Document files
        └── payment_proofs/  # Payment proofs
```

## Deployment to PythonAnywhere / النشر على PythonAnywhere

### Step 1: Upload Files / رفع الملفات

1. Create a PythonAnywhere account / إنشاء حساب
2. Upload all project files to `/home/yourusername/studenthub`
3. Or clone from Git repository

### Step 2: Install Dependencies / تثبيت المكتبات

Open a Bash console and run:

```bash
cd ~/studenthub
pip3 install --user -r requirements.txt
```

### Step 3: Initialize Database / تهيئة قاعدة البيانات

```bash
python3 seed.py
```

### Step 4: Configure WSGI / إعداد WSGI

Create/edit `/var/www/yourusername_pythonanywhere_com_wsgi.py`:

```python
import sys
import os

# Add project directory to path
project_home = '/home/yourusername/studenthub'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables
os.environ['SECRET_KEY'] = 'your-production-secret-key'

# Import Flask app
from app import app as application
```

### Step 5: Configure Static Files / إعداد الملفات الساكنة

In PythonAnywhere Web tab:
1. **Static files**: `/static/` → `/home/yourusername/studenthub/static/`
2. **Reload** the web app

### Step 6: Environment Variables / متغيرات البيئة

For production, set:
- `SECRET_KEY`: Strong random key / مفتاح قوي
- `DATABASE_URL`: PostgreSQL connection string (optional)

### Important Notes / ملاحظات مهمة

1. **File Storage**: PythonAnywhere has storage limits. Monitor uploaded files size.
2. **Database**: SQLite works for small projects. For larger projects, use PostgreSQL.
3. **Max Upload Size**: Adjust if needed (currently 50MB)
4. **Admin Account**: Change password after deployment!

## Security / الأمان

- CSRF protection enabled / حماية CSRF مفعلة
- Password hashing (Werkzeug) / تشفير كلمات المرور
- File upload validation / التحقق من الملفات
- Protected admin account / حساب إداري محمي
- Input sanitization / تعقيم الإدخالات

## Features Details / تفاصيل المميزات

### Videos / الفيديوهات
- YouTube embedding / تضمين يوتيوب
- Direct video upload (MP4, AVI, MOV, MKV)
- View count tracking / تتبع المشاهدات
- Progress tracking / تتبع التقدم

### Files / الملفات
- Supported formats: PDF, DOC, DOCX, PPT, PPTX, TXT, ZIP, RAR, Images
- Download count tracking / تتبع التحميلات
- Size limit: 50MB per file / حد أقصى 50 ميجا

### Community Forum / المنتدى
- Create posts and replies / إنشاء مشاركات وردود
- Edit within 15 minutes / التعديل خلال 15 دقيقة
- Admin can edit/delete anytime / الإدارة تستطيع التعديل والحذف

### Premium Membership / العضوية المميزة
- Manual payment request system / نظام طلبات دفع يدوي
- Payment proof upload / رفع إثبات الدفع
- Admin approval workflow / موافقة الإدارة

### Admin Panel / لوحة الإدارة
- User management / إدارة المستخدمين
- Payment requests approval / موافقة طلبات الدفع
- College/Department management / إدارة الكليات والأقسام
- Statistics dashboard / لوحة إحصائيات
- CSV export / تصدير البيانات

## Support / الدعم

For issues or questions:
- Email: info@studenthub.edu
- Create an issue on GitHub

## License / الترخيص

This project is for educational purposes.

---

Made with ❤️ for Science College Students
صُنع بحب لطلاب كلية العلوم
