# ==============================================================================
# FILE: run.py
# MÔ TẢ: File chính để khởi chạy ứng dụng Flask
# CÁCH CHẠY: python run.py
# ==============================================================================

from app import create_app, db

# Tạo ứng dụng Flask với cấu hình development
app = create_app('development')

if __name__ == '__main__':
    # Tạo tất cả các bảng trong database nếu chưa tồn tại
    with app.app_context():
        db.create_all()
        print("=" * 60)
        print("  WEBSITE THI TRẮC NGHIỆM TRỰC TUYẾN")
        print("  Môn: Python - Đồ án nhóm")
        print("=" * 60)
        print(f"  Server đang chạy tại: http://localhost:5000")
        print(f"  Admin: http://localhost:5000/admin")
        print("=" * 60)
        print("  Nhấn Ctrl+C để dừng server")
        print("=" * 60)
    
    # Chạy server Flask
    # debug=True: tự động reload khi code thay đổi
    # host='0.0.0.0': cho phép truy cập từ các máy khác trong mạng LAN
    app.run(debug=True, host='0.0.0.0', port=5000)
