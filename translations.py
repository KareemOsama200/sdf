# Bilingual translation system for StudentHub
# نظام الترجمة ثنائي اللغة لمنصة StudentHub

TRANSLATIONS = {
    'ar': {
        # Navigation / القوائم
        'home': 'الرئيسية',
        'videos': 'الفيديوهات',
        'files': 'المكتبة',
        'community': 'المنتدى',
        'premium': 'مميز',
        'dashboard': 'لوحة التحكم',
        'admin': 'الإدارة',
        'login': 'تسجيل الدخول',
        'register': 'تسجيل جديد',
        'logout': 'تسجيل الخروج',
        'language': 'اللغة',
        'search': 'بحث',
        
        # Home page / الصفحة الرئيسية
        'welcome': 'مرحباً بك في StudentHub',
        'welcome_desc': 'منصة تعليمية ومجتمعية لطلاب كلية العلوم',
        'get_started': 'ابدأ الآن',
        'learn_more': 'اعرف المزيد',
        'latest_videos': 'أحدث الفيديوهات',
        'latest_files': 'أحدث الملفات',
        'recent_posts': 'آخر المشاركات',
        
        # Authentication / التحقق
        'full_name': 'الاسم الكامل',
        'email': 'البريد الإلكتروني',
        'phone': 'رقم الهاتف',
        'password': 'كلمة المرور',
        'confirm_password': 'تأكيد كلمة المرور',
        'college': 'الكلية',
        'department': 'القسم',
        'specialization': 'التخصص',
        'group_number': 'رقم المجموعة',
        'remember_me': 'تذكرني',
        'forgot_password': 'نسيت كلمة المرور؟',
        'have_account': 'لديك حساب؟',
        'no_account': 'ليس لديك حساب؟',
        'register_now': 'سجل الآن',
        
        # Dashboard / لوحة التحكم
        'my_dashboard': 'لوحتي',
        'my_profile': 'ملفي الشخصي',
        'my_videos': 'فيديوهاتي',
        'my_files': 'ملفاتي',
        'my_posts': 'مشاركاتي',
        'edit_profile': 'تعديل الملف الشخصي',
        'change_password': 'تغيير كلمة المرور',
        
        # Videos / الفيديوهات
        'add_video': 'إضافة فيديو',
        'video_title': 'عنوان الفيديو',
        'video_description': 'وصف الفيديو',
        'youtube_url': 'رابط YouTube',
        'upload_video': 'رفع ملف فيديو',
        'video_type': 'نوع الفيديو',
        'watch_video': 'مشاهدة',
        'continue_watching': 'واصل المشاهدة',
        'views': 'مشاهدة',
        
        # Files / الملفات
        'add_file': 'إضافة ملف',
        'file_title': 'عنوان الملف',
        'file_description': 'وصف الملف',
        'upload_file': 'رفع الملف',
        'file_type': 'نوع الملف',
        'download': 'تحميل',
        'downloads': 'تحميل',
        
        # Community / المنتدى
        'new_post': 'مشاركة جديدة',
        'post_title': 'عنوان المشاركة',
        'post_content': 'محتوى المشاركة',
        'post': 'نشر',
        'reply': 'رد',
        'edit': 'تعديل',
        'delete': 'حذف',
        'replies': 'الردود',
        'reply_to': 'الرد على',
        
        # Premium / المميز
        'become_premium': 'اشترك في العضوية المميزة',
        'premium_features': 'مميزات العضوية',
        'payment_methods': 'طرق الدفع',
        'vodafone_cash': 'فودافون كاش',
        'bank_transfer': 'تحويل بنكي',
        'visa_card': 'بطاقة فيزا',
        'transaction_id': 'رقم العملية',
        'payment_proof': 'إثبات الدفع',
        'send_notification': 'إرسال الإشعار',
        'already_premium': 'أنت مشترك مميز',
        'pending_approval': 'في انتظار الموافقة',
        
        # Admin / الإدارة
        'admin_dashboard': 'لوحة الإدارة',
        'users': 'المستخدمين',
        'colleges': 'الكليات',
        'departments': 'الأقسام',
        'groups': 'المجموعات',
        'payment_requests': 'طلبات الدفع',
        'approve': 'قبول',
        'reject': 'رفض',
        'statistics': 'الإحصائيات',
        'export_csv': 'تصدير CSV',
        'total_users': 'إجمالي المستخدمين',
        'total_videos': 'إجمالي الفيديوهات',
        'total_files': 'إجمالي الملفات',
        'total_posts': 'إجمالي المشاركات',
        
        # Common / عام
        'save': 'حفظ',
        'cancel': 'إلغاء',
        'submit': 'إرسال',
        'close': 'إغلاق',
        'back': 'رجوع',
        'next': 'التالي',
        'previous': 'السابق',
        'loading': 'جاري التحميل...',
        'no_results': 'لا توجد نتائج',
        'success': 'تم بنجاح',
        'error': 'حدث خطأ',
        'confirm': 'تأكيد',
        'created_at': 'تاريخ الإنشاء',
        'updated_at': 'تاريخ التحديث',
        'actions': 'الإجراءات',
        'filter': 'تصفية',
        'all': 'الكل',
        'select': 'اختر',
        
        # Messages / الرسائل
        'login_success': 'تم تسجيل الدخول بنجاح',
        'login_failed': 'فشل تسجيل الدخول',
        'register_success': 'تم التسجيل بنجاح',
        'register_failed': 'فشل التسجيل',
        'logout_success': 'تم تسجيل الخروج بنجاح',
        'update_success': 'تم التحديث بنجاح',
        'delete_success': 'تم الحذف بنجاح',
        'upload_success': 'تم الرفع بنجاح',
        'invalid_file': 'ملف غير صالح',
        'file_too_large': 'الملف كبير جداً',
        'permission_denied': 'ليس لديك صلاحية',
        'not_found': 'غير موجود',
        
        # Footer / التذييل
        'privacy_policy': 'سياسة الخصوصية',
        'terms_of_service': 'شروط الخدمة',
        'contact_us': 'اتصل بنا',
        'about': 'عن المنصة',
        'copyright': 'جميع الحقوق محفوظة',
    },
    'en': {
        # Navigation
        'home': 'Home',
        'videos': 'Videos',
        'files': 'Files',
        'community': 'Community',
        'premium': 'Premium',
        'dashboard': 'Dashboard',
        'admin': 'Admin',
        'login': 'Login',
        'register': 'Register',
        'logout': 'Logout',
        'language': 'Language',
        'search': 'Search',
        
        # Home page
        'welcome': 'Welcome to StudentHub',
        'welcome_desc': 'Educational and Community Platform for Science College Students',
        'get_started': 'Get Started',
        'learn_more': 'Learn More',
        'latest_videos': 'Latest Videos',
        'latest_files': 'Latest Files',
        'recent_posts': 'Recent Posts',
        
        # Authentication
        'full_name': 'Full Name',
        'email': 'Email',
        'phone': 'Phone Number',
        'password': 'Password',
        'confirm_password': 'Confirm Password',
        'college': 'College',
        'department': 'Department',
        'specialization': 'Specialization',
        'group_number': 'Group Number',
        'remember_me': 'Remember Me',
        'forgot_password': 'Forgot Password?',
        'have_account': 'Have an account?',
        'no_account': "Don't have an account?",
        'register_now': 'Register Now',
        
        # Dashboard
        'my_dashboard': 'My Dashboard',
        'my_profile': 'My Profile',
        'my_videos': 'My Videos',
        'my_files': 'My Files',
        'my_posts': 'My Posts',
        'edit_profile': 'Edit Profile',
        'change_password': 'Change Password',
        
        # Videos
        'add_video': 'Add Video',
        'video_title': 'Video Title',
        'video_description': 'Video Description',
        'youtube_url': 'YouTube URL',
        'upload_video': 'Upload Video File',
        'video_type': 'Video Type',
        'watch_video': 'Watch',
        'continue_watching': 'Continue Watching',
        'views': 'Views',
        
        # Files
        'add_file': 'Add File',
        'file_title': 'File Title',
        'file_description': 'File Description',
        'upload_file': 'Upload File',
        'file_type': 'File Type',
        'download': 'Download',
        'downloads': 'Downloads',
        
        # Community
        'new_post': 'New Post',
        'post_title': 'Post Title',
        'post_content': 'Post Content',
        'post': 'Post',
        'reply': 'Reply',
        'edit': 'Edit',
        'delete': 'Delete',
        'replies': 'Replies',
        'reply_to': 'Reply to',
        
        # Premium
        'become_premium': 'Become Premium Member',
        'premium_features': 'Premium Features',
        'payment_methods': 'Payment Methods',
        'vodafone_cash': 'Vodafone Cash',
        'bank_transfer': 'Bank Transfer',
        'visa_card': 'Visa Card',
        'transaction_id': 'Transaction ID',
        'payment_proof': 'Payment Proof',
        'send_notification': 'Send Notification',
        'already_premium': 'You are Premium',
        'pending_approval': 'Pending Approval',
        
        # Admin
        'admin_dashboard': 'Admin Dashboard',
        'users': 'Users',
        'colleges': 'Colleges',
        'departments': 'Departments',
        'groups': 'Groups',
        'payment_requests': 'Payment Requests',
        'approve': 'Approve',
        'reject': 'Reject',
        'statistics': 'Statistics',
        'export_csv': 'Export CSV',
        'total_users': 'Total Users',
        'total_videos': 'Total Videos',
        'total_files': 'Total Files',
        'total_posts': 'Total Posts',
        
        # Common
        'save': 'Save',
        'cancel': 'Cancel',
        'submit': 'Submit',
        'close': 'Close',
        'back': 'Back',
        'next': 'Next',
        'previous': 'Previous',
        'loading': 'Loading...',
        'no_results': 'No Results',
        'success': 'Success',
        'error': 'Error',
        'confirm': 'Confirm',
        'created_at': 'Created At',
        'updated_at': 'Updated At',
        'actions': 'Actions',
        'filter': 'Filter',
        'all': 'All',
        'select': 'Select',
        
        # Messages
        'login_success': 'Logged in successfully',
        'login_failed': 'Login failed',
        'register_success': 'Registered successfully',
        'register_failed': 'Registration failed',
        'logout_success': 'Logged out successfully',
        'update_success': 'Updated successfully',
        'delete_success': 'Deleted successfully',
        'upload_success': 'Uploaded successfully',
        'invalid_file': 'Invalid file',
        'file_too_large': 'File is too large',
        'permission_denied': 'Permission denied',
        'not_found': 'Not found',
        
        # Footer
        'privacy_policy': 'Privacy Policy',
        'terms_of_service': 'Terms of Service',
        'contact_us': 'Contact Us',
        'about': 'About',
        'copyright': 'All Rights Reserved',
    }
}

def get_translation(key, lang='ar'):
    """Get translation for a key in specified language"""
    return TRANSLATIONS.get(lang, {}).get(key, key)

def translate(key):
    """Helper function to use in templates"""
    from flask import session
    lang = session.get('lang', 'ar')
    return get_translation(key, lang)
