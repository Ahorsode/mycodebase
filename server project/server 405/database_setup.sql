-- MariaDB Database Setup Script
-- Run this script in your MariaDB client to create the database and tables

-- Create database
CREATE DATABASE IF NOT EXISTS client_server_db;
USE client_server_db;

-- Create users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create messages table
CREATE TABLE IF NOT EXISTS messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Insert sample data (optional)
INSERT INTO users (username, email) VALUES 
('john_doe', 'john@example.com'),
('jane_smith', 'jane@example.com')
ON DUPLICATE KEY UPDATE username=username;

INSERT INTO messages (user_id, message) VALUES 
(1, 'Hello from John!'),
(2, 'Hi there from Jane!')
ON DUPLICATE KEY UPDATE message=message;

-- Show tables
SHOW TABLES;

-- Show sample data
SELECT * FROM users;
SELECT * FROM messages;
