-- ==============================================================================
-- FILE: database.sql
-- MÔ TẢ: Script SQL tạo database và các bảng cho hệ thống Quiz Online
-- CSDL: MySQL 8.0+
-- ==============================================================================

-- =========================================================================
-- BƯỚC 1: TẠO DATABASE
-- =========================================================================
-- Xóa database cũ nếu tồn tại (cẩn thận khi dùng lệnh này!)
-- DROP DATABASE IF EXISTS quiz_db;

-- Tạo database mới với charset UTF-8
CREATE DATABASE IF NOT EXISTS quiz_db 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

-- Chọn database để làm việc
USE quiz_db;

-- =========================================================================
-- BƯỚC 2: TẠO BẢNG USERS (Người dùng)
-- =========================================================================
-- Bảng này lưu thông tin tài khoản người dùng (cả user và admin)
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,          -- Khóa chính, tự tăng
    username VARCHAR(50) NOT NULL UNIQUE,       -- Tên đăng nhập, không trùng
    email VARCHAR(100) NOT NULL UNIQUE,         -- Email, không trùng
    password_hash VARCHAR(255) NOT NULL,        -- Mật khẩu đã mã hóa
    full_name VARCHAR(100) NOT NULL,            -- Họ và tên đầy đủ
    role VARCHAR(10) NOT NULL DEFAULT 'user',   -- Vai trò: 'user' hoặc 'admin'
    is_active BOOLEAN NOT NULL DEFAULT TRUE,    -- Trạng thái: TRUE = hoạt động
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- Ngày tạo tài khoản
    
    -- Indexes để tăng tốc truy vấn
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_role (role)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =========================================================================
-- BƯỚC 3: TẠO BẢNG SUBJECTS (Môn học)
-- =========================================================================
-- Bảng này lưu danh sách các môn học / chủ đề thi
CREATE TABLE IF NOT EXISTS subjects (
    id INT AUTO_INCREMENT PRIMARY KEY,          -- Khóa chính
    name VARCHAR(100) NOT NULL UNIQUE,          -- Tên môn học
    description TEXT,                           -- Mô tả môn học
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =========================================================================
-- BƯỚC 4: TẠO BẢNG EXAMS (Đề thi)
-- =========================================================================
-- Bảng này lưu danh sách các đề thi
CREATE TABLE IF NOT EXISTS exams (
    id INT AUTO_INCREMENT PRIMARY KEY,          -- Khóa chính
    title VARCHAR(200) NOT NULL,                -- Tên đề thi
    description TEXT,                           -- Mô tả đề thi
    subject_id INT NOT NULL,                    -- Khóa ngoại -> subjects
    duration INT NOT NULL DEFAULT 30,           -- Thời gian làm bài (phút)
    total_questions INT NOT NULL DEFAULT 10,    -- Số câu hỏi dự kiến
    is_active BOOLEAN NOT NULL DEFAULT TRUE,    -- Trạng thái: TRUE = đang mở
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    -- Khóa ngoại liên kết với bảng subjects
    FOREIGN KEY (subject_id) REFERENCES subjects(id) 
        ON DELETE RESTRICT ON UPDATE CASCADE,
    
    INDEX idx_subject (subject_id),
    INDEX idx_active (is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =========================================================================
-- BƯỚC 5: TẠO BẢNG QUESTIONS (Câu hỏi)
-- =========================================================================
-- Bảng này lưu danh sách câu hỏi trắc nghiệm
CREATE TABLE IF NOT EXISTS questions (
    id INT AUTO_INCREMENT PRIMARY KEY,          -- Khóa chính
    exam_id INT NOT NULL,                       -- Khóa ngoại -> exams
    content TEXT NOT NULL,                      -- Nội dung câu hỏi
    option_a VARCHAR(500) NOT NULL,             -- Đáp án A
    option_b VARCHAR(500) NOT NULL,             -- Đáp án B
    option_c VARCHAR(500) NOT NULL,             -- Đáp án C
    option_d VARCHAR(500) NOT NULL,             -- Đáp án D
    correct_answer CHAR(1) NOT NULL,            -- Đáp án đúng: 'A', 'B', 'C', 'D'
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    -- Khóa ngoại liên kết với bảng exams
    FOREIGN KEY (exam_id) REFERENCES exams(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    
    INDEX idx_exam (exam_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =========================================================================
-- BƯỚC 6: TẠO BẢNG RESULTS (Kết quả thi)
-- =========================================================================
-- Bảng này lưu kết quả mỗi lần thi của user
CREATE TABLE IF NOT EXISTS results (
    id INT AUTO_INCREMENT PRIMARY KEY,          -- Khóa chính
    user_id INT NOT NULL,                       -- Khóa ngoại -> users
    exam_id INT NOT NULL,                       -- Khóa ngoại -> exams
    score FLOAT NOT NULL DEFAULT 0,             -- Điểm số (0-10)
    total_questions INT NOT NULL DEFAULT 0,     -- Tổng số câu hỏi
    correct_count INT NOT NULL DEFAULT 0,       -- Số câu trả lời đúng
    started_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- Thời gian bắt đầu
    finished_at DATETIME,                       -- Thời gian kết thúc
    
    -- Khóa ngoại
    FOREIGN KEY (user_id) REFERENCES users(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (exam_id) REFERENCES exams(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    
    INDEX idx_user (user_id),
    INDEX idx_exam (exam_id),
    INDEX idx_finished (finished_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =========================================================================
-- BƯỚC 7: TẠO BẢNG USER_ANSWERS (Câu trả lời chi tiết)
-- =========================================================================
-- Bảng này lưu chi tiết từng câu trả lời của user trong một lần thi
CREATE TABLE IF NOT EXISTS user_answers (
    id INT AUTO_INCREMENT PRIMARY KEY,          -- Khóa chính
    result_id INT NOT NULL,                     -- Khóa ngoại -> results
    question_id INT NOT NULL,                   -- Khóa ngoại -> questions
    selected_answer CHAR(1),                    -- Đáp án user chọn (có thể NULL nếu bỏ trống)
    is_correct BOOLEAN NOT NULL DEFAULT FALSE,  -- Đúng hay sai
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    
    -- Khóa ngoại
    FOREIGN KEY (result_id) REFERENCES results(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (question_id) REFERENCES questions(id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    
    INDEX idx_result (result_id),
    INDEX idx_question (question_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =========================================================================
-- BƯỚC 8: KIỂM TRA BẢNG ĐÃ TẠO
-- =========================================================================
SHOW TABLES;

-- =========================================================================
-- GHI CHÚ
-- =========================================================================
-- 1. ENGINE=InnoDB: Hỗ trợ khóa ngoại và transaction
-- 2. CHARSET=utf8mb4: Hỗ trợ tiếng Việt và emoji
-- 3. ON DELETE CASCADE: Tự động xóa dữ liệu liên quan
-- 4. INDEX: Tạo chỉ mục để tăng tốc truy vấn
-- =========================================================================
