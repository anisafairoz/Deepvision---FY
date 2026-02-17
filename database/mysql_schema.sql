-- Database Schema for DeepVision
-- Run this to initialize the MySQL Database

CREATE DATABASE IF NOT EXISTS deepvision_db;
USE deepvision_db;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(80) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'operator',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS video_sources (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    source_url VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS alerts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    video_source_id INT,
    threat_level VARCHAR(20) NOT NULL,
    description VARCHAR(255),
    detected_objects TEXT,
    frame_image_path VARCHAR(255),
    is_verified BOOLEAN DEFAULT FALSE,
    feedback_status VARCHAR(20) DEFAULT 'pending',
    FOREIGN KEY (video_source_id) REFERENCES video_sources(id)
);
