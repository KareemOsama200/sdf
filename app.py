# Main Flask application for StudentHub
# التطبيق الرئيسي لمنصة StudentHub

import os
from flask import Flask, render_template, redirect, url_for, flash, request, session, send_from_directory
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
from datetime import datetime
import csv
from io import StringIO

from config import Config
from models import db, User, College, Department, Video, VideoProgress, File, Post, PaymentRequest
from forms import (RegistrationForm, LoginForm, VideoForm, FileUploadForm, PostForm, 
                  ReplyForm, PaymentRequestForm, CollegeForm, DepartmentForm, SearchForm)
from translations import translate, TRANSLATIONS

# Initialize Flask app / تهيئة التطبيق
app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions / تهيئة الإضافات
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    """Load user by ID / تحميل المستخدم بالمعرف"""
    return User.query.get(int(user_id))

# Template context processor for translations / معالج السياق للترجمات
@app.context_processor
def inject_translations():
    """Inject translation function into all templates"""
    lang = session.get('lang', app.config['DEFAULT_LANGUAGE'])
    return dict(
        t=translate,
        lang=lang,
        translations=TRANSLATIONS.get(lang, {})
    )

# Helper functions / الدوال المساعدة
def allowed_file(filename, file_category):
    """Check if file extension is allowed / التحقق من امتداد الملف"""
    if '.' not in filename:
        return False
    ext = filename.rsplit('.', 1)[1].lower()
    return ext in app.config['ALLOWED_EXTENSIONS'].get(file_category, set())

def save_upload_file(file, subfolder):
    """Save uploaded file securely / حفظ الملف بشكل آمن"""
    if file and file.filename:
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
        filename = timestamp + filename
        
        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], subfolder)
        os.makedirs(upload_path, exist_ok=True)
        
        filepath = os.path.join(upload_path, filename)
        file.save(filepath)
        return os.path.join(subfolder, filename)
    return None

# Routes / المسارات

@app.route('/')
def index():
    """Home page / الصفحة الرئيسية"""
    latest_videos = Video.query.order_by(Video.created_at.desc()).limit(6).all()
    latest_files = File.query.order_by(File.created_at.desc()).limit(6).all()
    recent_posts = Post.query.filter_by(parent_id=None).order_by(Post.created_at.desc()).limit(5).all()
    
    return render_template('index.html', 
                         videos=latest_videos, 
                         files=latest_files, 
                         posts=recent_posts)

@app.route('/language/<lang>')
def set_language(lang):
    """Switch language / تبديل اللغة"""
    if lang in app.config['LANGUAGES']:
        session['lang'] = lang
    return redirect(request.referrer or url_for('index'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration / تسجيل المستخدم"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = RegistrationForm()
    
    # Populate college and department choices / ملء خيارات الكليات والأقسام
    form.college_id.choices = [(0, 'Select College')] + \
        [(c.id, c.name_ar if session.get('lang', 'ar') == 'ar' else c.name_en) 
         for c in College.query.all()]
    form.department_id.choices = [(0, 'Select Department')] + \
        [(d.id, d.name_ar if session.get('lang', 'ar') == 'ar' else d.name_en) 
         for d in Department.query.all()]
    
    if form.validate_on_submit():
        user = User(
            full_name=form.full_name.data,
            email=form.email.data,
            phone=form.phone.data,
            college_id=form.college_id.data if form.college_id.data != 0 else None,
            department_id=form.department_id.data if form.department_id.data != 0 else None,
            specialization=form.specialization.data,
            group_number=form.group_number.data
        )
        user.set_password(form.password.data)
        
        db.session.add(user)
        db.session.commit()
        
        flash(translate('register_success'), 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login / تسجيل الدخول"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        
        if user and user.check_password(form.password.data):
            if not user.is_active:
                flash(translate('permission_denied'), 'danger')
                return redirect(url_for('login'))
            
            login_user(user, remember=form.remember_me.data)
            flash(translate('login_success'), 'success')
            
            next_page = request.args.get('next')
            if user.is_admin:
                return redirect(next_page or url_for('admin_dashboard'))
            return redirect(next_page or url_for('dashboard'))
        else:
            flash(translate('login_failed'), 'danger')
    
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    """User logout / تسجيل الخروج"""
    logout_user()
    flash(translate('logout_success'), 'success')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard / لوحة المستخدم"""
    user_videos = current_user.videos.order_by(Video.created_at.desc()).limit(5).all()
    user_files = current_user.files.order_by(File.created_at.desc()).limit(5).all()
    user_posts = current_user.posts.filter_by(parent_id=None).order_by(Post.created_at.desc()).limit(5).all()
    
    return render_template('dashboard.html', 
                         videos=user_videos, 
                         files=user_files, 
                         posts=user_posts)

@app.route('/videos')
def videos():
    """Videos page / صفحة الفيديوهات"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')
    
    query = Video.query
    if category:
        query = query.filter_by(category=category)
    
    videos_pagination = query.order_by(Video.created_at.desc()).paginate(
        page=page, per_page=app.config['VIDEOS_PER_PAGE'], error_out=False
    )
    
    return render_template('videos.html', videos=videos_pagination)

@app.route('/video/add', methods=['GET', 'POST'])
@login_required
def add_video():
    """Add new video / إضافة فيديو جديد"""
    form = VideoForm()
    
    if form.validate_on_submit():
        video = Video(
            title=form.title.data,
            description=form.description.data,
            video_type=form.video_type.data,
            category=form.category.data,
            subject=form.subject.data,
            user_id=current_user.id
        )
        
        if form.video_type.data == 'youtube':
            video.youtube_url = form.youtube_url.data
        elif form.video_type.data == 'upload' and form.video_file.data:
            video_path = save_upload_file(form.video_file.data, 'videos')
            video.video_file = video_path
        
        db.session.add(video)
        db.session.commit()
        
        flash(translate('upload_success'), 'success')
        return redirect(url_for('videos'))
    
    return render_template('video_add.html', form=form)

@app.route('/video/watch/<int:id>')
def watch_video(id):
    """Watch video page / صفحة مشاهدة الفيديو"""
    video = Video.query.get_or_404(id)
    video.views += 1
    
    # Get or create progress record / الحصول على أو إنشاء سجل التقدم
    progress = None
    if current_user.is_authenticated:
        progress = VideoProgress.query.filter_by(
            user_id=current_user.id, 
            video_id=video.id
        ).first()
        if not progress:
            progress = VideoProgress(user_id=current_user.id, video_id=video.id)
            db.session.add(progress)
    
    db.session.commit()
    
    return render_template('watch.html', video=video, progress=progress)

@app.route('/files')
def files():
    """Files page / صفحة الملفات"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')
    
    query = File.query
    if category:
        query = query.filter_by(category=category)
    
    files_pagination = query.order_by(File.created_at.desc()).paginate(
        page=page, per_page=app.config['FILES_PER_PAGE'], error_out=False
    )
    
    return render_template('files.html', files=files_pagination)

@app.route('/file/add', methods=['GET', 'POST'])
@login_required
def add_file():
    """Add new file / إضافة ملف جديد"""
    form = FileUploadForm()
    
    if form.validate_on_submit():
        if form.file.data:
            file_path = save_upload_file(form.file.data, 'files')
            file_size = request.files['file'].content_length or 0
            
            # Determine file type / تحديد نوع الملف
            ext = form.file.data.filename.rsplit('.', 1)[1].lower()
            file_type = 'document'
            if ext in ['png', 'jpg', 'jpeg', 'gif']:
                file_type = 'image'
            elif ext in ['zip', 'rar']:
                file_type = 'archive'
            
            file_obj = File(
                title=form.title.data,
                description=form.description.data,
                filename=file_path,
                file_type=file_type,
                file_size=file_size,
                category=form.category.data,
                subject=form.subject.data,
                user_id=current_user.id
            )
            
            db.session.add(file_obj)
            db.session.commit()
            
            flash(translate('upload_success'), 'success')
            return redirect(url_for('files'))
    
    return render_template('file_add.html', form=form)

@app.route('/file/download/<int:id>')
@login_required
def download_file(id):
    """Download file / تحميل الملف"""
    file = File.query.get_or_404(id)
    file.downloads += 1
    db.session.commit()
    
    upload_dir = app.config['UPLOAD_FOLDER']
    file_dir = os.path.dirname(os.path.join(upload_dir, file.filename))
    file_name = os.path.basename(file.filename)
    
    return send_from_directory(file_dir, file_name, as_attachment=True)

@app.route('/community')
def community():
    """Community forum / المنتدى المجتمعي"""
    page = request.args.get('page', 1, type=int)
    
    posts_pagination = Post.query.filter_by(parent_id=None).order_by(
        Post.created_at.desc()
    ).paginate(page=page, per_page=app.config['POSTS_PER_PAGE'], error_out=False)
    
    return render_template('community.html', posts=posts_pagination)

@app.route('/community/post/new', methods=['GET', 'POST'])
@login_required
def new_post():
    """Create new post / إنشاء مشاركة جديدة"""
    form = PostForm()
    
    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            user_id=current_user.id
        )
        
        db.session.add(post)
        db.session.commit()
        
        flash(translate('success'), 'success')
        return redirect(url_for('community'))
    
    return render_template('post_new.html', form=form)

@app.route('/community/post/<int:id>')
def view_post(id):
    """View post and replies / عرض المشاركة والردود"""
    post = Post.query.get_or_404(id)
    form = ReplyForm()
    
    return render_template('post_view.html', post=post, form=form)

@app.route('/community/post/<int:id>/reply', methods=['POST'])
@login_required
def reply_post(id):
    """Reply to post / الرد على المشاركة"""
    post = Post.query.get_or_404(id)
    form = ReplyForm()
    
    if form.validate_on_submit():
        reply = Post(
            title=f"Re: {post.title}",
            content=form.content.data,
            user_id=current_user.id,
            parent_id=post.id
        )
        
        db.session.add(reply)
        db.session.commit()
        
        flash(translate('success'), 'success')
    
    return redirect(url_for('view_post', id=id))

@app.route('/community/post/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_post(id):
    """Edit post / تعديل المشاركة"""
    post = Post.query.get_or_404(id)
    
    if not post.can_edit(current_user):
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('community'))
    
    form = PostForm(obj=post)
    
    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        post.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        flash(translate('update_success'), 'success')
        return redirect(url_for('view_post', id=id))
    
    return render_template('post_edit.html', form=form, post=post)

@app.route('/community/post/<int:id>/delete', methods=['POST'])
@login_required
def delete_post(id):
    """Delete post / حذف المشاركة"""
    post = Post.query.get_or_404(id)
    
    if not current_user.is_admin and post.user_id != current_user.id:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('community'))
    
    db.session.delete(post)
    db.session.commit()
    
    flash(translate('delete_success'), 'success')
    return redirect(url_for('community'))

@app.route('/premium', methods=['GET', 'POST'])
@login_required
def premium():
    """Premium membership page / صفحة العضوية المميزة"""
    form = PaymentRequestForm()
    
    # Check existing requests / التحقق من الطلبات الموجودة
    existing_request = PaymentRequest.query.filter_by(
        user_id=current_user.id, 
        status='pending'
    ).first()
    
    if form.validate_on_submit():
        proof_path = None
        if form.proof_image.data:
            proof_path = save_upload_file(form.proof_image.data, 'payment_proofs')
        
        payment_request = PaymentRequest(
            user_id=current_user.id,
            transaction_id=form.transaction_id.data,
            payment_method=form.payment_method.data,
            notes=form.notes.data,
            proof_image=proof_path
        )
        
        db.session.add(payment_request)
        db.session.commit()
        
        flash(translate('success'), 'success')
        return redirect(url_for('premium'))
    
    return render_template('premium.html', form=form, existing_request=existing_request)

@app.route('/search')
def search():
    """Search page / صفحة البحث"""
    query = request.args.get('q', '')
    filter_type = request.args.get('filter', 'all')
    
    results = {
        'videos': [],
        'files': [],
        'posts': []
    }
    
    if query:
        if filter_type in ['all', 'videos']:
            results['videos'] = Video.query.filter(
                Video.title.contains(query) | Video.description.contains(query)
            ).limit(10).all()
        
        if filter_type in ['all', 'files']:
            results['files'] = File.query.filter(
                File.title.contains(query) | File.description.contains(query)
            ).limit(10).all()
        
        if filter_type in ['all', 'posts']:
            results['posts'] = Post.query.filter(
                Post.title.contains(query) | Post.content.contains(query)
            ).limit(10).all()
    
    return render_template('search.html', query=query, results=results, filter_type=filter_type)

# Admin routes / مسارات الإدارة

@app.route('/admin')
@login_required
def admin_dashboard():
    """Admin dashboard / لوحة الإدارة"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    stats = {
        'users': User.query.count(),
        'videos': Video.query.count(),
        'files': File.query.count(),
        'posts': Post.query.filter_by(parent_id=None).count(),
        'pending_payments': PaymentRequest.query.filter_by(status='pending').count()
    }
    
    return render_template('admin/dashboard.html', stats=stats)

@app.route('/admin/users')
@login_required
def admin_users():
    """Manage users / إدارة المستخدمين"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    page = request.args.get('page', 1, type=int)
    users = User.query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    
    return render_template('admin/users.html', users=users)

@app.route('/admin/user/<int:id>/delete', methods=['POST'])
@login_required
def admin_delete_user(id):
    """Delete user / حذف مستخدم"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    user = User.query.get_or_404(id)
    
    # Prevent deleting protected admin / منع حذف الأدمن المحمي
    if user.is_protected:
        flash('Cannot delete protected admin account!', 'danger')
        return redirect(url_for('admin_users'))
    
    db.session.delete(user)
    db.session.commit()
    
    flash(translate('delete_success'), 'success')
    return redirect(url_for('admin_users'))

@app.route('/admin/payments')
@login_required
def admin_payments():
    """Manage payment requests / إدارة طلبات الدفع"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    page = request.args.get('page', 1, type=int)
    status = request.args.get('status', 'pending')
    
    query = PaymentRequest.query
    if status != 'all':
        query = query.filter_by(status=status)
    
    payments = query.order_by(PaymentRequest.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    
    return render_template('admin/payments.html', payments=payments, status=status)

@app.route('/admin/payment/<int:id>/approve', methods=['POST'])
@login_required
def admin_approve_payment(id):
    """Approve payment request / قبول طلب الدفع"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    payment = PaymentRequest.query.get_or_404(id)
    payment.status = 'approved'
    payment.processed_by = current_user.id
    payment.processed_at = datetime.utcnow()
    
    # Grant premium access / منح العضوية المميزة
    user = User.query.get(payment.user_id)
    user.is_premium = True
    
    db.session.commit()
    
    flash(translate('success'), 'success')
    return redirect(url_for('admin_payments'))

@app.route('/admin/payment/<int:id>/reject', methods=['POST'])
@login_required
def admin_reject_payment(id):
    """Reject payment request / رفض طلب الدفع"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    payment = PaymentRequest.query.get_or_404(id)
    payment.status = 'rejected'
    payment.processed_by = current_user.id
    payment.processed_at = datetime.utcnow()
    
    db.session.commit()
    
    flash(translate('success'), 'success')
    return redirect(url_for('admin_payments'))

@app.route('/admin/colleges', methods=['GET', 'POST'])
@login_required
def admin_colleges():
    """Manage colleges / إدارة الكليات"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    form = CollegeForm()
    
    if form.validate_on_submit():
        college = College(
            name_ar=form.name_ar.data,
            name_en=form.name_en.data
        )
        db.session.add(college)
        db.session.commit()
        flash(translate('success'), 'success')
        return redirect(url_for('admin_colleges'))
    
    colleges = College.query.all()
    return render_template('admin/colleges.html', form=form, colleges=colleges)

@app.route('/admin/departments', methods=['GET', 'POST'])
@login_required
def admin_departments():
    """Manage departments / إدارة الأقسام"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    form = DepartmentForm()
    form.college_id.choices = [(c.id, c.name_ar) for c in College.query.all()]
    
    if form.validate_on_submit():
        department = Department(
            name_ar=form.name_ar.data,
            name_en=form.name_en.data,
            college_id=form.college_id.data
        )
        db.session.add(department)
        db.session.commit()
        flash(translate('success'), 'success')
        return redirect(url_for('admin_departments'))
    
    departments = Department.query.all()
    return render_template('admin/departments.html', form=form, departments=departments)

@app.route('/admin/export/users')
@login_required
def admin_export_users():
    """Export users to CSV / تصدير المستخدمين إلى CSV"""
    if not current_user.is_admin:
        flash(translate('permission_denied'), 'danger')
        return redirect(url_for('index'))
    
    from flask import Response
    
    def generate():
        data = StringIO()
        writer = csv.writer(data)
        
        # Header
        writer.writerow(['ID', 'Full Name', 'Email', 'Phone', 'College', 'Department', 
                        'Premium', 'Created At'])
        yield data.getvalue()
        data.seek(0)
        data.truncate(0)
        
        # Data
        users = User.query.all()
        for user in users:
            college_name = user.college.name_ar if user.college else ''
            dept_name = user.department.name_ar if user.department else ''
            writer.writerow([
                user.id, user.full_name, user.email, user.phone,
                college_name, dept_name, 'Yes' if user.is_premium else 'No',
                user.created_at.strftime('%Y-%m-%d')
            ])
            yield data.getvalue()
            data.seek(0)
            data.truncate(0)
    
    return Response(
        generate(),
        mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=users.csv'}
    )

# Static pages / الصفحات الثابتة

@app.route('/privacy')
def privacy():
    """Privacy policy page / صفحة سياسة الخصوصية"""
    return render_template('privacy.html')

@app.route('/terms')
def terms():
    """Terms of service page / صفحة شروط الخدمة"""
    return render_template('terms.html')

@app.route('/contact')
def contact():
    """Contact us page / صفحة اتصل بنا"""
    return render_template('contact.html')

# Error handlers / معالجات الأخطاء

@app.errorhandler(404)
def not_found_error(error):
    return render_template('errors/404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('errors/500.html'), 500

# Create database tables / إنشاء جداول قاعدة البيانات
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
