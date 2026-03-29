# ==============================================================================
# FILE: seed.py
# MÔ TẢ: Script tạo dữ liệu mẫu cho hệ thống Quiz Online
# CÁCH CHẠY: python seed.py
# ==============================================================================

from app import create_app, db
from app.models import User, Subject, Exam, Question

def seed_database():
    """
    Hàm tạo dữ liệu mẫu cho hệ thống.
    Bao gồm: 1 admin, 3 users, 3 môn học, 5 đề thi, 30+ câu hỏi
    """
    
    app = create_app('development')
    
    with app.app_context():
        print("=" * 60)
        print("  SEED DATABASE - Tạo dữ liệu mẫu")
        print("=" * 60)
        
        # Xóa dữ liệu cũ (nếu có)
        print("\n[1/5] Xóa dữ liệu cũ...")
        db.drop_all()
        db.create_all()
        
        # =====================================================================
        # TẠO USERS
        # =====================================================================
        print("[2/5] Tạo tài khoản người dùng...")
        
        # Admin
        admin = User(
            username='admin',
            email='admin@quiz.com',
            full_name='Quản trị viên',
            role='admin',
            is_active=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        # User 1
        user1 = User(
            username='user1',
            email='user1@quiz.com',
            full_name='Nguyễn Văn A',
            role='user',
            is_active=True
        )
        user1.set_password('user123')
        db.session.add(user1)
        
        # User 2
        user2 = User(
            username='user2',
            email='user2@quiz.com',
            full_name='Trần Thị B',
            role='user',
            is_active=True
        )
        user2.set_password('user123')
        db.session.add(user2)
        
        # User 3
        user3 = User(
            username='user3',
            email='user3@quiz.com',
            full_name='Lê Văn C',
            role='user',
            is_active=True
        )
        user3.set_password('user123')
        db.session.add(user3)
        
        db.session.commit()
        print("   ✓ Đã tạo 1 admin và 3 users")
        
        # =====================================================================
        # TẠO MÔN HỌC
        # =====================================================================
        print("[3/5] Tạo môn học...")
        
        subject_python = Subject(
            name='Lập trình Python',
            description='Các câu hỏi về ngôn ngữ lập trình Python cơ bản và nâng cao'
        )
        db.session.add(subject_python)
        
        subject_web = Subject(
            name='Lập trình Web',
            description='Các câu hỏi về HTML, CSS, JavaScript và phát triển web'
        )
        db.session.add(subject_web)
        
        subject_db = Subject(
            name='Cơ sở dữ liệu',
            description='Các câu hỏi về SQL, MySQL và thiết kế database'
        )
        db.session.add(subject_db)
        
        db.session.commit()
        print("   ✓ Đã tạo 3 môn học")
        
        # =====================================================================
        # TẠO ĐỀ THI VÀ CÂU HỎI - PYTHON
        # =====================================================================
        print("[4/5] Tạo đề thi và câu hỏi...")
        
        # Đề thi Python 1
        exam_py1 = Exam(
            title='Python Cơ Bản - Đề 1',
            description='Kiểm tra kiến thức cơ bản về Python: biến, kiểu dữ liệu, toán tử',
            subject_id=1,
            duration=15,
            total_questions=10,
            is_active=True
        )
        db.session.add(exam_py1)
        db.session.commit()
        
        # Câu hỏi Python 1
        python_questions_1 = [
            {
                'content': 'Python là ngôn ngữ lập trình thuộc loại nào?',
                'option_a': 'Ngôn ngữ biên dịch (Compiled)',
                'option_b': 'Ngôn ngữ thông dịch (Interpreted)',
                'option_c': 'Ngôn ngữ máy (Machine)',
                'option_d': 'Ngôn ngữ hợp ngữ (Assembly)',
                'correct_answer': 'B'
            },
            {
                'content': 'Đâu là cách khai báo biến đúng trong Python?',
                'option_a': 'int x = 10',
                'option_b': 'var x = 10',
                'option_c': 'x = 10',
                'option_d': 'let x = 10',
                'correct_answer': 'C'
            },
            {
                'content': 'Hàm print() trong Python dùng để làm gì?',
                'option_a': 'Nhập dữ liệu từ bàn phím',
                'option_b': 'In dữ liệu ra màn hình',
                'option_c': 'Tính toán',
                'option_d': 'Lưu dữ liệu vào file',
                'correct_answer': 'B'
            },
            {
                'content': 'Kiểu dữ liệu nào sau đây KHÔNG có trong Python?',
                'option_a': 'int',
                'option_b': 'float',
                'option_c': 'char',
                'option_d': 'str',
                'correct_answer': 'C'
            },
            {
                'content': 'Kết quả của phép toán 10 // 3 trong Python là?',
                'option_a': '3.33',
                'option_b': '3',
                'option_c': '1',
                'option_d': '10',
                'correct_answer': 'B'
            },
            {
                'content': 'Trong Python, comment một dòng sử dụng ký tự gì?',
                'option_a': '//',
                'option_b': '/* */',
                'option_c': '#',
                'option_d': '--',
                'correct_answer': 'C'
            },
            {
                'content': 'Hàm nào dùng để lấy độ dài của một list?',
                'option_a': 'size()',
                'option_b': 'length()',
                'option_c': 'count()',
                'option_d': 'len()',
                'correct_answer': 'D'
            },
            {
                'content': 'Đâu là cách tạo list rỗng trong Python?',
                'option_a': 'list = {}',
                'option_b': 'list = []',
                'option_c': 'list = ()',
                'option_d': 'list = ""',
                'correct_answer': 'B'
            },
            {
                'content': 'Toán tử ** trong Python dùng để làm gì?',
                'option_a': 'Nhân',
                'option_b': 'Chia',
                'option_c': 'Lũy thừa',
                'option_d': 'Chia lấy dư',
                'correct_answer': 'C'
            },
            {
                'content': 'Kết quả của "Hello" + " World" là gì?',
                'option_a': 'HelloWorld',
                'option_b': 'Hello World',
                'option_c': 'Lỗi',
                'option_d': 'Hello + World',
                'correct_answer': 'B'
            }
        ]
        
        for q in python_questions_1:
            question = Question(exam_id=exam_py1.id, **q)
            db.session.add(question)
        
        # Đề thi Python 2 - OOP
        exam_py2 = Exam(
            title='Python OOP - Đề 1',
            description='Kiểm tra kiến thức về lập trình hướng đối tượng trong Python',
            subject_id=1,
            duration=20,
            total_questions=10,
            is_active=True
        )
        db.session.add(exam_py2)
        db.session.commit()
        
        python_questions_2 = [
            {
                'content': 'OOP là viết tắt của cụm từ nào?',
                'option_a': 'Object Oriented Programming',
                'option_b': 'Object Order Programming',
                'option_c': 'Original Object Programming',
                'option_d': 'Open Object Programming',
                'correct_answer': 'A'
            },
            {
                'content': 'Từ khóa nào dùng để tạo class trong Python?',
                'option_a': 'def',
                'option_b': 'class',
                'option_c': 'object',
                'option_d': 'new',
                'correct_answer': 'B'
            },
            {
                'content': 'Phương thức __init__ trong Python dùng để làm gì?',
                'option_a': 'Hủy đối tượng',
                'option_b': 'Khởi tạo đối tượng',
                'option_c': 'In đối tượng',
                'option_d': 'Sao chép đối tượng',
                'correct_answer': 'B'
            },
            {
                'content': 'Tham số self trong class Python đại diện cho gì?',
                'option_a': 'Class hiện tại',
                'option_b': 'Instance (đối tượng) hiện tại',
                'option_c': 'Module hiện tại',
                'option_d': 'File hiện tại',
                'correct_answer': 'B'
            },
            {
                'content': 'Tính đóng gói (Encapsulation) là gì?',
                'option_a': 'Cho phép một class kế thừa từ class khác',
                'option_b': 'Ẩn dữ liệu và chỉ cho phép truy cập qua phương thức',
                'option_c': 'Một phương thức có nhiều hình thức khác nhau',
                'option_d': 'Định nghĩa class trừu tượng',
                'correct_answer': 'B'
            },
            {
                'content': 'Từ khóa nào dùng để kế thừa class trong Python?',
                'option_a': 'extends',
                'option_b': 'inherits',
                'option_c': 'class Child(Parent)',
                'option_d': 'implements',
                'correct_answer': 'C'
            },
            {
                'content': 'Trong Python, thuộc tính private được đánh dấu bằng gì?',
                'option_a': 'private keyword',
                'option_b': 'Dấu _ ở đầu',
                'option_c': 'Dấu __ ở đầu',
                'option_d': 'Dấu # ở đầu',
                'correct_answer': 'C'
            },
            {
                'content': 'Đa hình (Polymorphism) trong OOP là gì?',
                'option_a': 'Một class có thể kế thừa nhiều class',
                'option_b': 'Một phương thức có thể hoạt động khác nhau với các đối tượng khác nhau',
                'option_c': 'Ẩn giấu dữ liệu',
                'option_d': 'Tạo class mới từ class cũ',
                'correct_answer': 'B'
            },
            {
                'content': 'Hàm super() trong Python dùng để làm gì?',
                'option_a': 'Tạo đối tượng mới',
                'option_b': 'Gọi phương thức của class cha',
                'option_c': 'Xóa đối tượng',
                'option_d': 'Kiểm tra kiểu dữ liệu',
                'correct_answer': 'B'
            },
            {
                'content': '@property trong Python là gì?',
                'option_a': 'Comment',
                'option_b': 'Decorator để tạo getter/setter',
                'option_c': 'Từ khóa khai báo biến',
                'option_d': 'Tên phương thức đặc biệt',
                'correct_answer': 'B'
            }
        ]
        
        for q in python_questions_2:
            question = Question(exam_id=exam_py2.id, **q)
            db.session.add(question)
        
        # =====================================================================
        # TẠO ĐỀ THI - WEB
        # =====================================================================
        exam_web = Exam(
            title='HTML & CSS Cơ Bản',
            description='Kiểm tra kiến thức cơ bản về HTML và CSS',
            subject_id=2,
            duration=15,
            total_questions=10,
            is_active=True
        )
        db.session.add(exam_web)
        db.session.commit()
        
        web_questions = [
            {
                'content': 'HTML là viết tắt của cụm từ nào?',
                'option_a': 'Hyper Text Markup Language',
                'option_b': 'High Text Markup Language',
                'option_c': 'Hyper Text Making Language',
                'option_d': 'Home Tool Markup Language',
                'correct_answer': 'A'
            },
            {
                'content': 'Thẻ nào dùng để tạo tiêu đề lớn nhất trong HTML?',
                'option_a': '<h6>',
                'option_b': '<heading>',
                'option_c': '<h1>',
                'option_d': '<head>',
                'correct_answer': 'C'
            },
            {
                'content': 'CSS là viết tắt của cụm từ nào?',
                'option_a': 'Creative Style Sheets',
                'option_b': 'Cascading Style Sheets',
                'option_c': 'Computer Style Sheets',
                'option_d': 'Colorful Style Sheets',
                'correct_answer': 'B'
            },
            {
                'content': 'Thuộc tính nào dùng để đổi màu chữ trong CSS?',
                'option_a': 'font-color',
                'option_b': 'text-color',
                'option_c': 'color',
                'option_d': 'fgcolor',
                'correct_answer': 'C'
            },
            {
                'content': 'Thẻ nào dùng để tạo liên kết trong HTML?',
                'option_a': '<link>',
                'option_b': '<a>',
                'option_c': '<href>',
                'option_d': '<url>',
                'correct_answer': 'B'
            },
            {
                'content': 'Trong CSS, id selector được biểu thị bằng ký tự nào?',
                'option_a': '.',
                'option_b': '#',
                'option_c': '*',
                'option_d': '@',
                'correct_answer': 'B'
            },
            {
                'content': 'Thẻ nào dùng để tạo danh sách không có thứ tự?',
                'option_a': '<ol>',
                'option_b': '<li>',
                'option_c': '<ul>',
                'option_d': '<list>',
                'correct_answer': 'C'
            },
            {
                'content': 'Thuộc tính nào dùng để căn giữa một block element?',
                'option_a': 'text-align: center',
                'option_b': 'margin: auto',
                'option_c': 'align: center',
                'option_d': 'center: true',
                'correct_answer': 'B'
            },
            {
                'content': 'Thẻ nào dùng để chèn hình ảnh trong HTML?',
                'option_a': '<image>',
                'option_b': '<picture>',
                'option_c': '<img>',
                'option_d': '<photo>',
                'correct_answer': 'C'
            },
            {
                'content': 'Cách viết comment trong HTML là gì?',
                'option_a': '// comment',
                'option_b': '/* comment */',
                'option_c': '<!-- comment -->',
                'option_d': '# comment',
                'correct_answer': 'C'
            }
        ]
        
        for q in web_questions:
            question = Question(exam_id=exam_web.id, **q)
            db.session.add(question)
        
        # =====================================================================
        # TẠO ĐỀ THI - DATABASE
        # =====================================================================
        exam_db1 = Exam(
            title='SQL Cơ Bản - Đề 1',
            description='Kiểm tra kiến thức cơ bản về SQL và MySQL',
            subject_id=3,
            duration=20,
            total_questions=10,
            is_active=True
        )
        db.session.add(exam_db1)
        db.session.commit()
        
        db_questions = [
            {
                'content': 'SQL là viết tắt của cụm từ nào?',
                'option_a': 'Structured Query Language',
                'option_b': 'Simple Query Language',
                'option_c': 'Standard Query Language',
                'option_d': 'System Query Language',
                'correct_answer': 'A'
            },
            {
                'content': 'Lệnh nào dùng để lấy dữ liệu từ bảng?',
                'option_a': 'GET',
                'option_b': 'FETCH',
                'option_c': 'SELECT',
                'option_d': 'RETRIEVE',
                'correct_answer': 'C'
            },
            {
                'content': 'Lệnh nào dùng để thêm dữ liệu vào bảng?',
                'option_a': 'ADD',
                'option_b': 'INSERT',
                'option_c': 'CREATE',
                'option_d': 'APPEND',
                'correct_answer': 'B'
            },
            {
                'content': 'Khóa chính (Primary Key) dùng để làm gì?',
                'option_a': 'Bảo mật dữ liệu',
                'option_b': 'Xác định duy nhất mỗi bản ghi',
                'option_c': 'Liên kết hai bảng',
                'option_d': 'Mã hóa dữ liệu',
                'correct_answer': 'B'
            },
            {
                'content': 'Lệnh WHERE dùng để làm gì?',
                'option_a': 'Sắp xếp dữ liệu',
                'option_b': 'Nhóm dữ liệu',
                'option_c': 'Lọc dữ liệu theo điều kiện',
                'option_d': 'Đếm số bản ghi',
                'correct_answer': 'C'
            },
            {
                'content': 'Lệnh nào dùng để xóa bảng hoàn toàn?',
                'option_a': 'DELETE TABLE',
                'option_b': 'REMOVE TABLE',
                'option_c': 'DROP TABLE',
                'option_d': 'TRUNCATE TABLE',
                'correct_answer': 'C'
            },
            {
                'content': 'Foreign Key (Khóa ngoại) dùng để làm gì?',
                'option_a': 'Mã hóa dữ liệu',
                'option_b': 'Liên kết hai bảng với nhau',
                'option_c': 'Xác định bản ghi duy nhất',
                'option_d': 'Sắp xếp dữ liệu',
                'correct_answer': 'B'
            },
            {
                'content': 'Lệnh ORDER BY dùng để làm gì?',
                'option_a': 'Lọc dữ liệu',
                'option_b': 'Sắp xếp dữ liệu',
                'option_c': 'Nhóm dữ liệu',
                'option_d': 'Đếm dữ liệu',
                'correct_answer': 'B'
            },
            {
                'content': 'Hàm COUNT() trong SQL dùng để làm gì?',
                'option_a': 'Tính tổng',
                'option_b': 'Đếm số bản ghi',
                'option_c': 'Tính trung bình',
                'option_d': 'Tìm giá trị lớn nhất',
                'correct_answer': 'B'
            },
            {
                'content': 'JOIN trong SQL dùng để làm gì?',
                'option_a': 'Xóa dữ liệu',
                'option_b': 'Kết hợp dữ liệu từ nhiều bảng',
                'option_c': 'Tạo bảng mới',
                'option_d': 'Sao chép dữ liệu',
                'correct_answer': 'B'
            }
        ]
        
        for q in db_questions:
            question = Question(exam_id=exam_db1.id, **q)
            db.session.add(question)
        
        # Đề thi Database 2
        exam_db2 = Exam(
            title='Thiết kế Database',
            description='Kiểm tra kiến thức về thiết kế cơ sở dữ liệu',
            subject_id=3,
            duration=15,
            total_questions=5,
            is_active=True
        )
        db.session.add(exam_db2)
        db.session.commit()
        
        db_questions_2 = [
            {
                'content': 'Chuẩn hóa (Normalization) dữ liệu nhằm mục đích gì?',
                'option_a': 'Tăng dung lượng database',
                'option_b': 'Giảm dư thừa dữ liệu',
                'option_c': 'Tăng tốc độ truy vấn',
                'option_d': 'Mã hóa dữ liệu',
                'correct_answer': 'B'
            },
            {
                'content': 'Quan hệ 1-n nghĩa là gì?',
                'option_a': 'Một bản ghi bảng A liên kết với một bản ghi bảng B',
                'option_b': 'Một bản ghi bảng A liên kết với nhiều bản ghi bảng B',
                'option_c': 'Nhiều bản ghi bảng A liên kết với nhiều bản ghi bảng B',
                'option_d': 'Không có liên kết',
                'correct_answer': 'B'
            },
            {
                'content': 'ERD là viết tắt của cụm từ nào?',
                'option_a': 'Entity Relationship Diagram',
                'option_b': 'Extended Relation Design',
                'option_c': 'Entity Record Database',
                'option_d': 'External Relation Data',
                'correct_answer': 'A'
            },
            {
                'content': 'AUTO_INCREMENT trong MySQL dùng để làm gì?',
                'option_a': 'Tự động tăng giá trị cột',
                'option_b': 'Tự động xóa dữ liệu',
                'option_c': 'Tự động sao lưu',
                'option_d': 'Tự động mã hóa',
                'correct_answer': 'A'
            },
            {
                'content': 'Kiểu dữ liệu VARCHAR khác INT ở điểm nào?',
                'option_a': 'VARCHAR lưu số, INT lưu chữ',
                'option_b': 'VARCHAR lưu chuỗi ký tự, INT lưu số nguyên',
                'option_c': 'VARCHAR nhanh hơn INT',
                'option_d': 'Không có sự khác biệt',
                'correct_answer': 'B'
            }
        ]
        
        for q in db_questions_2:
            question = Question(exam_id=exam_db2.id, **q)
            db.session.add(question)
        
        db.session.commit()
        print("   ✓ Đã tạo 5 đề thi với 45 câu hỏi")
        
        # =====================================================================
        # HOÀN THÀNH
        # =====================================================================
        print("\n[5/5] Hoàn thành!")
        print("=" * 60)
        print("  DỮ LIỆU MẪU ĐÃ ĐƯỢC TẠO THÀNH CÔNG!")
        print("=" * 60)
        print("\n  THÔNG TIN ĐĂNG NHẬP:")
        print("  ---------------------")
        print("  Admin:  admin / admin123")
        print("  User 1: user1 / user123")
        print("  User 2: user2 / user123")
        print("  User 3: user3 / user123")
        print("\n  Chạy 'python run.py' để khởi động server!")
        print("=" * 60)


if __name__ == '__main__':
    seed_database()
