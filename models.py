# Database models for StudentHub
# نماذج قاعدة البيانات لمنصة StudentHub

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """User model / نموذج المستخدم"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    phone = db.Column(db.String(20), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    
    # Academic info / المعلومات الأكاديمية
    college_id = db.Column(db.Integer, db.ForeignKey('colleges.id'), nullable=True)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=True)
    specialization = db.Column(db.String(100), nullable=True)
    group_number = db.Column(db.String(20), nullable=True)
    
    # Status / الحالة
    is_admin = db.Column(db.Boolean, default=False)
    is_premium = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)
    is_protected = db.Column(db.Boolean, default=False)  # للحساب الإداري المحمي
    
    # Timestamps / التواريخ
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships / العلاقات
    college = db.relationship('College', backref='users')
    department = db.relationship('Department', backref='users')
    videos = db.relationship('Video', backref='uploader', lazy='dynamic', cascade='all, delete-orphan')
    files = db.relationship('File', backref='uploader', lazy='dynamic', cascade='all, delete-orphan')
    posts = db.relationship('Post', backref='author', lazy='dynamic', cascade='all, delete-orphan')
    video_progress = db.relationship('VideoProgress', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    payment_requests = db.relationship('PaymentRequest', foreign_keys='PaymentRequest.user_id', backref='user', lazy='dynamic', cascade='all, delete-orphan', overlaps='processor,processed_payments')
    
    def set_password(self, password):
        """Hash and set password / تشفير وحفظ كلمة المرور"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password / التحقق من كلمة المرور"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.email}>'


class College(db.Model):
    """College model / نموذج الكلية"""
    __tablename__ = 'colleges'
    
    id = db.Column(db.Integer, primary_key=True)
    name_ar = db.Column(db.String(100), nullable=False)
    name_en = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    departments = db.relationship('Department', backref='college', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<College {self.name_ar}>'


class Department(db.Model):
    """Department model / نموذج القسم"""
    __tablename__ = 'departments'
    
    id = db.Column(db.Integer, primary_key=True)
    name_ar = db.Column(db.String(100), nullable=False)
    name_en = db.Column(db.String(100), nullable=False)
    college_id = db.Column(db.Integer, db.ForeignKey('colleges.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Department {self.name_ar}>'


class Video(db.Model):
    """Video model / نموذج الفيديو"""
    __tablename__ = 'videos'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    
    # Video source / مصدر الفيديو
    video_type = db.Column(db.String(20), nullable=False)  # 'youtube' or 'upload'
    youtube_url = db.Column(db.String(255), nullable=True)
    video_file = db.Column(db.String(255), nullable=True)
    thumbnail = db.Column(db.String(255), nullable=True)
    
    # Categorization / التصنيف
    category = db.Column(db.String(50), nullable=True)
    subject = db.Column(db.String(100), nullable=True)
    
    # Stats / الإحصائيات
    views = db.Column(db.Integer, default=0)
    
    # Uploader / الناشر
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Timestamps / التواريخ
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships / العلاقات
    progress_records = db.relationship('VideoProgress', backref='video', lazy='dynamic', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Video {self.title}>'


class VideoProgress(db.Model):
    """Video watching progress / تقدم مشاهدة الفيديو"""
    __tablename__ = 'video_progress'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'), nullable=False)
    progress_seconds = db.Column(db.Integer, default=0)
    completed = db.Column(db.Boolean, default=False)
    last_watched = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<VideoProgress user={self.user_id} video={self.video_id}>'


class File(db.Model):
    """File model / نموذج الملف"""
    __tablename__ = 'files'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    filename = db.Column(db.String(255), nullable=False)
    file_type = db.Column(db.String(20), nullable=False)  # pdf, doc, image, etc.
    file_size = db.Column(db.Integer, nullable=False)  # in bytes
    
    # Categorization / التصنيف
    category = db.Column(db.String(50), nullable=True)
    subject = db.Column(db.String(100), nullable=True)
    
    # Stats / الإحصائيات
    downloads = db.Column(db.Integer, default=0)
    
    # Uploader / الناشر
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Timestamps / التواريخ
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<File {self.title}>'


class Post(db.Model):
    """Community post model / نموذج مشاركة المنتدى"""
    __tablename__ = 'posts'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    
    # Author / الكاتب
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Parent post for replies / المشاركة الأصلية للردود
    parent_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=True)
    
    # Timestamps / التواريخ
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships / العلاقات
    replies = db.relationship('Post', backref=db.backref('parent', remote_side=[id]), 
                            lazy='dynamic', cascade='all, delete-orphan')
    
    def can_edit(self, user):
        """Check if user can edit this post / التحقق من إمكانية التعديل"""
        from datetime import timedelta
        from config import Config
        
        if user.is_admin:
            return True
        if user.id != self.user_id:
            return False
        
        time_limit = timedelta(minutes=Config.EDIT_TIME_LIMIT)
        return (datetime.utcnow() - self.created_at) < time_limit
    
    def __repr__(self):
        return f'<Post {self.title}>'


class PaymentRequest(db.Model):
    """Premium payment request / طلب الدفع للعضوية المميزة"""
    __tablename__ = 'payment_requests'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Payment info / معلومات الدفع
    transaction_id = db.Column(db.String(100), nullable=False)
    payment_method = db.Column(db.String(50), nullable=False)  # vodafone, visa, bank
    notes = db.Column(db.Text, nullable=True)
    proof_image = db.Column(db.String(255), nullable=True)
    
    # Status / الحالة
    status = db.Column(db.String(20), default='pending')  # pending, approved, rejected
    
    # Admin response / رد الإدارة
    admin_notes = db.Column(db.Text, nullable=True)
    processed_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    processed_at = db.Column(db.DateTime, nullable=True)
    
    # Timestamps / التواريخ
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships / العلاقات - specify foreign_keys to avoid ambiguity
    processor = db.relationship('User', foreign_keys=[processed_by], backref='processed_payments', overlaps='payment_requests')
    
    def __repr__(self):
        return f'<PaymentRequest {self.transaction_id}>'
