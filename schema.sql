-- Library Management System Database Schema
-- Run this in your Supabase SQL Editor

-- Create books table
CREATE TABLE IF NOT EXISTS books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    genre VARCHAR(100) NOT NULL,
    total_copies INTEGER NOT NULL DEFAULT 1,
    available_copies INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create students table
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    class VARCHAR(50) NOT NULL,
    roll_number VARCHAR(50) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create issued_books table
CREATE TABLE IF NOT EXISTS issued_books (
    id SERIAL PRIMARY KEY,
    book_id INTEGER REFERENCES books(id) ON DELETE CASCADE,
    student_id INTEGER REFERENCES students(id) ON DELETE CASCADE,
    student_name VARCHAR(255) NOT NULL,
    issue_date DATE NOT NULL DEFAULT CURRENT_DATE,
    due_date DATE NOT NULL,
    return_date DATE,
    status VARCHAR(20) NOT NULL DEFAULT 'issued' CHECK (status IN ('issued', 'returned')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_books_title ON books(title);
CREATE INDEX IF NOT EXISTS idx_books_author ON books(author);
CREATE INDEX IF NOT EXISTS idx_books_genre ON books(genre);
CREATE INDEX IF NOT EXISTS idx_issued_books_status ON issued_books(status);
CREATE INDEX IF NOT EXISTS idx_students_roll ON students(roll_number);

-- Insert sample data for demonstration
INSERT INTO books (title, author, genre, total_copies, available_copies) VALUES
    ('The Great Gatsby', 'F. Scott Fitzgerald', 'Fiction', 3, 3),
    ('To Kill a Mockingbird', 'Harper Lee', 'Fiction', 2, 2),
    ('1984', 'George Orwell', 'Science Fiction', 4, 4),
    ('Pride and Prejudice', 'Jane Austen', 'Romance', 2, 2),
    ('The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 3, 3);

INSERT INTO students (name, class, roll_number) VALUES
    ('Rahul Sharma', '12-A', 'A001'),
    ('Priya Singh', '12-B', 'B002'),
    ('Amit Kumar', '12-A', 'A003');
