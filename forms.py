# Forms for StudentHub using Flask-WTF
# نماذج الإدخال لمنصة StudentHub

from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, BooleanField, TextAreaField, SelectField, IntegerField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional, ValidationError
from models import User

class RegistrationForm(FlaskForm):
    """User registration form / نموذج التسجيل"""
    full_name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=20)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', 
                                    validators=[DataRequired(), EqualTo('password')])
    
    college_id = SelectField('College', coerce=int, validators=[Optional()])
    department_id = SelectField('Department', coerce=int, validators=[Optional()])
    specialization = StringField('Specialization', validators=[Optional(), Length(max=100)])
    group_number = StringField('Group Number', validators=[Optional(), Length(max=20)])
    
    def validate_email(self, email):
        """Check if email already exists / التحقق من وجود البريد"""
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Email already registered.')


class LoginForm(FlaskForm):
    """User login form / نموذج تسجيل الدخول"""
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')


class VideoForm(FlaskForm):
    """Video upload/add form / نموذج إضافة فيديو"""
    title = StringField('Title', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[Optional()])
    video_type = SelectField('Video Type', choices=[('youtube', 'YouTube'), ('upload', 'Upload')],
                            validators=[DataRequired()])
    youtube_url = StringField('YouTube URL', validators=[Optional(), Length(max=255)])
    video_file = FileField('Video File', validators=[
        FileAllowed(['mp4', 'avi', 'mov', 'mkv'], 'Videos only!')
    ])
    category = StringField('Category', validators=[Optional(), Length(max=50)])
    subject = StringField('Subject', validators=[Optional(), Length(max=100)])


class FileUploadForm(FlaskForm):
    """File upload form / نموذج رفع ملف"""
    title = StringField('Title', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[Optional()])
    file = FileField('File', validators=[
        DataRequired(),
        FileAllowed(['pdf', 'doc', 'docx', 'ppt', 'pptx', 'txt', 'zip', 'rar', 
                    'png', 'jpg', 'jpeg', 'gif'], 'Invalid file type!')
    ])
    category = StringField('Category', validators=[Optional(), Length(max=50)])
    subject = StringField('Subject', validators=[Optional(), Length(max=100)])


class PostForm(FlaskForm):
    """Community post form / نموذج مشاركة المنتدى"""
    title = StringField('Title', validators=[DataRequired(), Length(max=200)])
    content = TextAreaField('Content', validators=[DataRequired()])


class ReplyForm(FlaskForm):
    """Reply form / نموذج الرد"""
    content = TextAreaField('Content', validators=[DataRequired()])


class PaymentRequestForm(FlaskForm):
    """Premium payment request form / نموذج طلب الدفع المميز"""
    transaction_id = StringField('Transaction ID', validators=[DataRequired(), Length(max=100)])
    payment_method = SelectField('Payment Method', 
                                choices=[('vodafone', 'Vodafone Cash'), 
                                        ('visa', 'Visa Card'),
                                        ('bank', 'Bank Transfer')],
                                validators=[DataRequired()])
    notes = TextAreaField('Notes', validators=[Optional()])
    proof_image = FileField('Payment Proof', validators=[
        FileAllowed(['png', 'jpg', 'jpeg', 'pdf'], 'Images or PDF only!')
    ])


class CollegeForm(FlaskForm):
    """College form / نموذج الكلية"""
    name_ar = StringField('Name (Arabic)', validators=[DataRequired(), Length(max=100)])
    name_en = StringField('Name (English)', validators=[DataRequired(), Length(max=100)])


class DepartmentForm(FlaskForm):
    """Department form / نموذج القسم"""
    name_ar = StringField('Name (Arabic)', validators=[DataRequired(), Length(max=100)])
    name_en = StringField('Name (English)', validators=[DataRequired(), Length(max=100)])
    college_id = SelectField('College', coerce=int, validators=[DataRequired()])


class SearchForm(FlaskForm):
    """Search form / نموذج البحث"""
    query = StringField('Search', validators=[DataRequired()])
    filter_type = SelectField('Filter', choices=[
        ('all', 'All'),
        ('videos', 'Videos'),
        ('files', 'Files'),
        ('posts', 'Posts')
    ], default='all')
