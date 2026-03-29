# 📝 WEBSITE THI TRẮC NGHIỆM TRỰC TUYẾN

## Đồ án môn Python - Flask & MySQL

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-orange.svg)](https://www.mysql.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)](https://getbootstrap.com/)

---

## 📋 MỤC LỤC

1. [Giới thiệu](#-giới-thiệu)
2. [Chức năng](#-chức-năng)
3. [Công nghệ sử dụng](#-công-nghệ-sử-dụng)
4. [Cấu trúc project](#-cấu-trúc-project)
5. [Hướng dẫn cài đặt](#-hướng-dẫn-cài-đặt)
6. [Hướng dẫn sử dụng](#-hướng-dẫn-sử-dụng)
7. [Tài khoản demo](#-tài-khoản-demo)
8. [Thành viên nhóm](#-thành-viên-nhóm)

---

## 📖 GIỚI THIỆU

**Quiz Online** là hệ thống thi trắc nghiệm trực tuyến được xây dựng bằng Python Flask và MySQL. Hệ thống cho phép:
- **Sinh viên**: Đăng ký, đăng nhập, làm bài thi trắc nghiệm, xem kết quả và lịch sử thi
- **Giáo viên/Admin**: Quản lý môn học, đề thi, câu hỏi, xem thống kê kết quả

### Đặc điểm nổi bật:
- ✅ Giao diện đẹp, responsive với Bootstrap 5
- ✅ Chấm điểm tự động ngay khi nộp bài
- ✅ Đồng hồ đếm ngược khi làm bài
- ✅ Phân quyền rõ ràng Admin/User
- ✅ Thiết kế OOP chuẩn
- ✅ Database MySQL chuẩn hóa

---

## ⚡ CHỨC NĂNG

### 👤 Người dùng (User/Sinh viên)
| Chức năng | Mô tả |
|-----------|-------|
| Đăng ký tài khoản | Tạo tài khoản mới với username, email, password |
| Đăng nhập / Đăng xuất | Xác thực người dùng |
| Xem danh sách đề thi | Lọc theo môn học |
| Làm bài thi | Chọn đáp án, đếm ngược thời gian |
| Nộp bài | Tự động khi hết giờ hoặc nhấn nộp |
| Xem kết quả | Điểm số, số câu đúng/sai, chi tiết từng câu |
| Xem lịch sử | Tất cả các lần thi trước đó |

### 🔧 Quản trị viên (Admin/Giáo viên)
| Chức năng | Mô tả |
|-----------|-------|
| Dashboard | Thống kê tổng quan |
| Quản lý người dùng | Thêm, sửa, xóa, khóa tài khoản |
| Quản lý môn học | CRUD môn học/chủ đề |
| Quản lý đề thi | Tạo đề, cấu hình thời gian, bật/tắt |
| Quản lý câu hỏi | Thêm câu hỏi 4 đáp án, chọn đáp án đúng |
| Xem kết quả thi | Chi tiết từng bài làm của user |
| Thống kê | Điểm trung bình, tỷ lệ đạt theo môn |

---

## 🛠 CÔNG NGHỆ SỬ DỤNG

| Công nghệ | Phiên bản | Mô tả |
|-----------|-----------|-------|
| Python | 3.8+ | Ngôn ngữ lập trình chính |
| Flask | 3.0 | Web framework |
| Flask-SQLAlchemy | 3.1 | ORM cho database |
| Flask-Login | 0.6 | Quản lý đăng nhập |
| Flask-WTF | 1.2 | Xử lý form |
| MySQL | 8.0 | Database |
| PyMySQL | 1.1 | MySQL connector |
| Bootstrap | 5.3 | CSS framework |
| Jinja2 | 3.1 | Template engine |

---

## 📁 CẤU TRÚC PROJECT

```
quiz_web/
│
├── app/                        # Package chính
│   ├── __init__.py            # Khởi tạo Flask app
│   ├── models.py              # OOP Models (6 classes)
│   ├── forms.py               # WTForms
│   ├── routes.py              # Routes cho User
│   ├── admin_routes.py        # Routes cho Admin
│   ├── auth_routes.py         # Routes xác thực
│   ├── utils.py               # Helper functions
│   │
│   ├── static/                # Static files
│   │   ├── css/style.css     # Custom CSS
│   │   └── js/main.js        # Custom JavaScript
│   │
│   └── templates/             # HTML templates
│       ├── base.html          # Template cơ sở
│       ├── index.html         # Trang chủ
│       ├── login.html         # Đăng nhập
│       ├── register.html      # Đăng ký
│       ├── exams.html         # Danh sách đề
│       ├── take_exam.html     # Làm bài
│       ├── result.html        # Kết quả
│       ├── history.html       # Lịch sử
│       └── admin/             # Templates admin
│
├── config.py                  # Cấu hình Flask
├── run.py                     # Entry point
├── requirements.txt           # Dependencies
├── seed.py                    # Tạo dữ liệu mẫu
├── database.sql               # SQL script
└── README.md                  # File này
```

---

## 🚀 HƯỚNG DẪN CÀI ĐẶT

### Bước 1: Cài đặt Python

1. Tải Python từ: https://www.python.org/downloads/
2. Cài đặt, **nhớ tick "Add Python to PATH"**
3. Kiểm tra:
   ```bash
   python --version
   # Hiển thị: Python 3.x.x
   ```

### Bước 2: Cài đặt MySQL

1. Tải MySQL từ: https://dev.mysql.com/downloads/mysql/
2. Cài đặt MySQL Server
3. Ghi nhớ **username** (mặc định: root) và **password** bạn đặt

### Bước 3: Tạo Database

Mở MySQL Command Line hoặc MySQL Workbench:

```sql
CREATE DATABASE quiz_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### Bước 4: Clone/Download Project

```bash
# Di chuyển đến thư mục project
cd D:\Vuong\Nam 3 Ki 2\Python\BaiTapCN\quiz_web
```

### Bước 5: Tạo môi trường ảo (Virtual Environment)

```bash
# Tạo môi trường ảo
python -m venv venv

# Kích hoạt môi trường ảo
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

### Bước 6: Cài đặt thư viện

```bash
pip install -r requirements.txt
```

### Bước 7: Cấu hình Database

Mở file `config.py` và sửa thông tin kết nối MySQL:

```python
MYSQL_USER = 'root'           # Username MySQL của bạn
MYSQL_PASSWORD = 'password'   # Password MySQL của bạn
MYSQL_HOST = 'localhost'
MYSQL_PORT = '3306'
MYSQL_DATABASE = 'quiz_db'
```

### Bước 8: Tạo dữ liệu mẫu

```bash
python seed.py
```

### Bước 9: Chạy ứng dụng

```bash
python run.py
```

### Bước 10: Truy cập website

Mở trình duyệt và truy cập:
- 🏠 **Trang chủ**: http://localhost:5000
- 🔧 **Admin**: http://localhost:5000/admin

---

## 📖 HƯỚNG DẪN SỬ DỤNG

### Đối với User (Sinh viên):

1. **Đăng ký tài khoản**: Click "Đăng ký" → Điền thông tin → Nhấn "Đăng ký"
2. **Đăng nhập**: Nhập username và password
3. **Chọn đề thi**: Vào "Đề thi" → Chọn đề muốn làm → Click "Chi tiết"
4. **Làm bài**: Đọc kỹ câu hỏi → Chọn 1 đáp án → Làm hết các câu
5. **Nộp bài**: Click "Nộp bài" hoặc chờ hết giờ
6. **Xem kết quả**: Xem điểm, số câu đúng/sai, và đáp án chi tiết

### Đối với Admin (Giáo viên):

1. **Đăng nhập admin**: username: `admin`, password: `admin123`
2. **Vào Dashboard**: Tự động chuyển đến trang quản trị
3. **Quản lý môn học**: Thêm mới các môn học/chủ đề
4. **Tạo đề thi**: Chọn môn → Đặt tên → Cấu hình thời gian
5. **Thêm câu hỏi**: Chọn đề → Nhập nội dung → Nhập 4 đáp án → Chọn đáp án đúng
6. **Xem kết quả**: Theo dõi điểm của sinh viên

---

## 🔑 TÀI KHOẢN DEMO

| Vai trò | Username | Password |
|---------|----------|----------|
| Admin | `admin` | `admin123` |
| User 1 | `user1` | `user123` |
| User 2 | `user2` | `user123` |
| User 3 | `user3` | `user123` |

---

## 👥 THÀNH VIÊN NHÓM

| STT | Họ và tên | MSSV | Nhiệm vụ |
|-----|-----------|------|----------|
| 1 | [Họ tên 1] | [MSSV] | Thiết kế database, Backend |
| 2 | [Họ tên 2] | [MSSV] | Frontend, Giao diện |
| 3 | [Họ tên 3] | [MSSV] | Testing, Báo cáo |
| ... | ... | ... | ... |

---

## 📝 GHI CHÚ

- Đảm bảo MySQL đang chạy trước khi khởi động ứng dụng
- Nếu gặp lỗi kết nối database, kiểm tra lại thông tin trong `config.py`
- Mọi thay đổi code cần restart server để có hiệu lực

---

## 📞 LIÊN HỆ

- **Email**: [email@example.com]
- **Giảng viên hướng dẫn**: [Tên GV]
- **Môn học**: Lập trình Python / Python OOP / Phát triển ứng dụng Web

---

**© 2024 - Đồ án môn Python**
