# Seed data for StudentHub database
# ملف البيانات التجريبية لقاعدة بيانات StudentHub

from app import app, db
from models import User, College, Department, Video, File, Post
from config import Config

def seed_database():
    """Populate database with initial data / ملء قاعدة البيانات ببيانات أولية"""
    
    with app.app_context():
        # Clear existing data / حذف البيانات الموجودة
        print("Clearing existing data...")
        db.drop_all()
        db.create_all()
        
        # Create protected admin user / إنشاء حساب الإداري المحمي
        print("Creating protected admin user...")
        admin = User(
            full_name='Administrator',
            email=Config.PROTECTED_ADMIN_EMAIL,
            phone='01000000000',
            is_admin=True,
            is_active=True,
            is_protected=True,
            is_premium=True
        )
        admin.set_password(Config.PROTECTED_ADMIN_PASSWORD)
        db.session.add(admin)
        
        # Create colleges / إنشاء الكليات
        print("Creating colleges...")
        college1 = College(name_ar='كلية العلوم', name_en='Faculty of Science')
        college2 = College(name_ar='كلية الهندسة', name_en='Faculty of Engineering')
        college3 = College(name_ar='كلية الطب', name_en='Faculty of Medicine')
        db.session.add_all([college1, college2, college3])
        db.session.flush()
        
        # Create departments / إنشاء الأقسام
        print("Creating departments...")
        dept1 = Department(name_ar='الرياضيات', name_en='Mathematics', college_id=college1.id)
        dept2 = Department(name_ar='الفيزياء', name_en='Physics', college_id=college1.id)
        dept3 = Department(name_ar='الكيمياء', name_en='Chemistry', college_id=college1.id)
        dept4 = Department(name_ar='علوم الحاسب', name_en='Computer Science', college_id=college1.id)
        dept5 = Department(name_ar='الأحياء', name_en='Biology', college_id=college1.id)
        db.session.add_all([dept1, dept2, dept3, dept4, dept5])
        db.session.flush()
        
        # Create test users / إنشاء مستخدمين تجريبيين
        print("Creating test users...")
        user1 = User(
            full_name='أحمد محمد',
            email='ahmed@test.com',
            phone='01111111111',
            college_id=college1.id,
            department_id=dept4.id,
            specialization='Computer Science',
            group_number='1',
            is_premium=True
        )
        user1.set_password('123456')
        
        user2 = User(
            full_name='فاطمة علي',
            email='fatima@test.com',
            phone='01222222222',
            college_id=college1.id,
            department_id=dept2.id,
            specialization='Physics',
            group_number='2'
        )
        user2.set_password('123456')
        
        user3 = User(
            full_name='محمد سعيد',
            email='mohamed@test.com',
            phone='01333333333',
            college_id=college1.id,
            department_id=dept1.id,
            specialization='Mathematics',
            group_number='1'
        )
        user3.set_password('123456')
        
        db.session.add_all([user1, user2, user3])
        db.session.flush()
        
        # Create sample videos / إنشاء فيديوهات تجريبية
        print("Creating sample videos...")
        video1 = Video(
            title='مقدمة في البرمجة بلغة Python',
            description='شرح أساسيات البرمجة بلغة Python للمبتدئين',
            video_type='youtube',
            youtube_url='https://www.youtube.com/watch?v=kqtD5dpn9C8',
            category='Programming',
            subject='Python',
            user_id=admin.id,
            views=150
        )
        
        video2 = Video(
            title='Introduction to Data Structures',
            description='Learn about arrays, linked lists, stacks, and queues',
            video_type='youtube',
            youtube_url='https://www.youtube.com/watch?v=RBSGKlAvoiM',
            category='Computer Science',
            subject='Data Structures',
            user_id=user1.id,
            views=85
        )
        
        video3 = Video(
            title='شرح قوانين نيوتن للحركة',
            description='شرح مفصل لقوانين نيوتن الثلاثة مع أمثلة عملية',
            video_type='youtube',
            youtube_url='https://www.youtube.com/watch?v=P3XDZ9d5OqI',
            category='Physics',
            subject='Mechanics',
            user_id=user2.id,
            views=120
        )
        
        db.session.add_all([video1, video2, video3])
        
        # Create sample files / إنشاء ملفات تجريبية
        print("Creating sample files...")
        file1 = File(
            title='مذكرة الجبر الخطي',
            description='مذكرة شاملة لمادة الجبر الخطي - الفصل الدراسي الأول',
            filename='linear_algebra_notes.pdf',
            file_type='document',
            file_size=2048000,
            category='Mathematics',
            subject='Linear Algebra',
            user_id=user3.id,
            downloads=45
        )
        
        file2 = File(
            title='Python Cheat Sheet',
            description='Quick reference guide for Python programming',
            filename='python_cheatsheet.pdf',
            file_type='document',
            file_size=1024000,
            category='Programming',
            subject='Python',
            user_id=user1.id,
            downloads=78
        )
        
        file3 = File(
            title='ملخص الديناميكا الحرارية',
            description='ملخص شامل لقوانين ومفاهيم الديناميكا الحرارية',
            filename='thermodynamics_summary.pdf',
            file_type='document',
            file_size=1536000,
            category='Physics',
            subject='Thermodynamics',
            user_id=user2.id,
            downloads=62
        )
        
        db.session.add_all([file1, file2, file3])
        
        # Create sample posts / إنشاء مشاركات تجريبية
        print("Creating sample posts...")
        post1 = Post(
            title='كيف أبدأ في تعلم البرمجة؟',
            content='السلام عليكم، أنا طالب جديد في قسم علوم الحاسب وأريد نصائح حول كيفية البدء في تعلم البرمجة. ما هي أفضل اللغات للبدء؟',
            user_id=user3.id
        )
        
        post2 = Post(
            title='Best resources for learning Calculus?',
            content='Hi everyone! I\'m struggling with Calculus and need some good resources. Any recommendations for books or online courses?',
            user_id=user2.id
        )
        
        post3 = Post(
            title='مواعيد الامتحانات النهائية',
            content='هل تم الإعلان عن جدول الامتحانات النهائية للفصل الدراسي الحالي؟ يرجى مشاركة أي معلومات متوفرة.',
            user_id=user1.id
        )
        
        # Create reply to first post / إنشاء رد على المشاركة الأولى
        reply1 = Post(
            title='Re: كيف أبدأ في تعلم البرمجة؟',
            content='أنصحك بالبدء مع Python، فهي لغة سهلة وقوية. يمكنك متابعة دورات مجانية على موقع Coursera أو YouTube.',
            user_id=user1.id,
            parent_id=1  # Will be set after post1 is committed
        )
        
        db.session.add_all([post1, post2, post3])
        db.session.flush()
        
        # Now set the parent_id correctly / الآن نضبط parent_id بشكل صحيح
        reply1.parent_id = post1.id
        db.session.add(reply1)
        
        # Commit all changes / حفظ جميع التغييرات
        db.session.commit()
        
        print("\n" + "="*50)
        print("Database seeded successfully! / تم ملء قاعدة البيانات بنجاح!")
        print("="*50)
        print("\nAdmin Credentials / بيانات الإداري:")
        print(f"Email: {Config.PROTECTED_ADMIN_EMAIL}")
        print(f"Password: {Config.PROTECTED_ADMIN_PASSWORD}")
        print("\nTest User Credentials / بيانات المستخدمين التجريبيين:")
        print("Email: ahmed@test.com | Password: 123456")
        print("Email: fatima@test.com | Password: 123456")
        print("Email: mohamed@test.com | Password: 123456")
        print("="*50 + "\n")

if __name__ == '__main__':
    seed_database()
