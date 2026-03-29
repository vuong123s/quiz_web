# ==============================================================================
# FILE: config.py
# MÔ TẢ: File cấu hình cho ứng dụng Flask
# TÁC GIẢ: Nhóm [Tên nhóm] - Môn Python
# ==============================================================================

import os

class Config:
    """
    Lớp cấu hình chính cho ứng dụng Flask.
    Chứa các thiết lập quan trọng như SECRET_KEY, kết nối Database, v.v.
    """
    
    # -------------------------------------------------------------------------
    # SECRET KEY - Khóa bí mật để mã hóa session và bảo mật form
    # -------------------------------------------------------------------------
    # Trong môi trường thực tế, nên đặt trong biến môi trường
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'khoa-bi-mat-cua-nhom-python-2024'
    
    # -------------------------------------------------------------------------
    # CẤU HÌNH MYSQL DATABASE
    # -------------------------------------------------------------------------
    # Cú pháp: mysql+pymysql://username:password@host:port/database_name
    # 
    # Hướng dẫn sửa đổi:
    # - root: tên đăng nhập MySQL (mặc định là root)
    # - password: mật khẩu MySQL của bạn (để trống nếu không có mật khẩu)
    # - localhost: địa chỉ server MySQL (localhost nếu chạy trên máy cá nhân)
    # - 3306: cổng MySQL (mặc định là 3306)
    # - quiz_db: tên database sẽ tạo
    # -------------------------------------------------------------------------
    
    # Lấy thông tin từ biến môi trường hoặc dùng giá trị mặc định
    MYSQL_USER = os.environ.get('MYSQL_USER') or 'root'
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD') or ''  # Để trống nếu không có password
    MYSQL_HOST = os.environ.get('MYSQL_HOST') or 'localhost'
    MYSQL_PORT = os.environ.get('MYSQL_PORT') or '3306'
    MYSQL_DATABASE = os.environ.get('MYSQL_DATABASE') or 'quiz_db'
    
    # Tạo chuỗi kết nối SQLAlchemy
    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}'
    
    # Tắt tính năng theo dõi thay đổi (tiết kiệm bộ nhớ)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # -------------------------------------------------------------------------
    # CẤU HÌNH BỔ SUNG
    # -------------------------------------------------------------------------
    
    # Số câu hỏi mặc định khi tạo đề thi
    DEFAULT_QUESTIONS_PER_EXAM = 10
    
    # Thời gian làm bài mặc định (phút)
    DEFAULT_EXAM_DURATION = 30
    
    # Điểm tối đa
    MAX_SCORE = 10.0


class DevelopmentConfig(Config):
    """Cấu hình cho môi trường phát triển"""
    DEBUG = True
    

class ProductionConfig(Config):
    """Cấu hình cho môi trường sản xuất"""
    DEBUG = False


class TestingConfig(Config):
    """Cấu hình cho môi trường kiểm thử"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'


# Dictionary để chọn cấu hình theo tên
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
