# Configuration file for StudentHub
# ملف الإعدادات لمنصة StudentHub

import os
from datetime import timedelta

class Config:
    """Base configuration / الإعدادات الأساسية"""
    
    # Secret key for session management / مفتاح سري لإدارة الجلسات
    SECRET_KEY = os.environ.get('SESSION_SECRET') or os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production-2024'
    
    # Database configuration / إعدادات قاعدة البيانات
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    # Use SQLite for simplicity (change to PostgreSQL for production)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'studenthub.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Protected admin credentials / بيانات الحساب الإداري المحمي
    PROTECTED_ADMIN_EMAIL = 'admin@studenthub.com'
    PROTECTED_ADMIN_PASSWORD = 'admin123'
    
    # File upload settings / إعدادات رفع الملفات
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB max file size
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
    ALLOWED_EXTENSIONS = {
        'video': {'mp4', 'avi', 'mov', 'mkv'},
        'file': {'pdf', 'doc', 'docx', 'ppt', 'pptx', 'txt', 'zip', 'rar'},
        'image': {'png', 'jpg', 'jpeg', 'gif', 'webp'}
    }
    
    # Language settings / إعدادات اللغة
    LANGUAGES = ['ar', 'en']
    DEFAULT_LANGUAGE = 'ar'
    
    # Session settings / إعدادات الجلسة
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    
    # Pagination / التصفح بالصفحات
    POSTS_PER_PAGE = 10
    VIDEOS_PER_PAGE = 12
    FILES_PER_PAGE = 15
    
    # Edit time limit (in minutes) / مدة التعديل المسموح بها (بالدقائق)
    EDIT_TIME_LIMIT = 15
