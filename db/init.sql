-- Create database
CREATE DATABASE IF NOT EXISTS ai_biz_db;
USE ai_biz_db;

-- Users table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('Admin', 'Analyst') DEFAULT 'Analyst',
    industry_preference VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Activity logs table
CREATE TABLE activity_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    action VARCHAR(255),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ip_address VARCHAR(45),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- File metadata table
CREATE TABLE file_metadata (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    filename VARCHAR(255),
    file_path VARCHAR(255),
    upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

INSERT INTO users (email, password_hash, role, industry_preference)
VALUES
('decency08@gmail.com', '$argon2id$v=19$m=65536,t=3,p=4$vELGC0u2K+MqRnqVIPxt/Q$ko76Zr5SzrivxCnSDMJq4kD7OuWo8ZIsr1YxlW3bKYs', 'Admin', 'Services'),
('juliusduru001@gmail.com', '$argon2id$v=19$m=65536,t=3,p=4$MdWz+mzJeMqFFo45/4nkgw$wjcWUQPAu0gPsWQy4oCIXOuX65r9zybE7UuxT1vMfbw', 'Analyst', 'Retail');