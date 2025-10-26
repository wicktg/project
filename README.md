# 📚 Library Management System

A simple, dark-themed Library Management System built for Class 12 Computer Science exhibition project using Python (Flask), SQL (Supabase), and file handling.

## Features

✅ **Book Management**
- Add, view, update, and delete books
- Track total copies and available stock
- Automatic stock updates on issue/return

✅ **Book Issuing System**
- Issue books to students
- Track due dates and return dates
- Automatic availability calculation

✅ **Search Functionality**
- Search by title, author, or genre
- Real-time search results

✅ **Action Logging**
- All actions logged to `logs/actions.txt`
- Timestamped entries for every operation

✅ **Dark Minimal Design**
- Clean, dark-themed interface (#121212 background)
- Responsive design for all devices
- Smooth animations and transitions

## Tech Stack

- **Backend:** Python (Flask)
- **Database:** Supabase (PostgreSQL)
- **Frontend:** HTML, CSS, JavaScript
- **File Handling:** Python file operations for logging
- **Deployment:** Vercel

## Project Structure

```
library_management_system/
├── api/
│   ├── app.py              # Flask backend API
│   └── index.py            # Vercel entry point
├── public/
│   ├── index.html          # Main HTML file
│   ├── dark.css            # Dark theme styles
│   └── script.js           # Frontend JavaScript
├── logs/
│   └── actions.txt         # Action logs (auto-generated)
├── .env                    # Environment variables (create from .env.example)
├── .env.example            # Example environment file
├── .gitignore              # Git ignore rules
├── requirements.txt        # Python dependencies
├── schema.sql              # Database schema
├── vercel.json             # Vercel deployment config
└── README.md               # Documentation
```

## Setup Instructions

### 1. Create Supabase Project

1. Go to [supabase.com](https://supabase.com) and create a free account
2. Create a new project
3. Go to **SQL Editor** and run the contents of `schema.sql`
4. Go to **Settings → API** and copy:
   - Project URL
   - `anon` public API key

### 2. Local Setup

1. Clone or download this repository

2. Create a `.env` file in the root directory:
```bash
cp .env.example .env
```

3. Edit `.env` and add your Supabase credentials:
```
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_anon_key
```

4. Install Python dependencies:
```bash
pip install -r requirements.txt
```

5. Run the application:
```bash
python api/app.py
```

6. Open your browser and visit: `http://localhost:5000`

### 3. Deploy to Vercel

1. Install Vercel CLI (optional):
```bash
npm install -g vercel
```

2. Push your code to GitHub

3. Go to [vercel.com](https://vercel.com) and import your repository

4. Add environment variables in Vercel:
   - Go to **Settings → Environment Variables**
   - Add `SUPABASE_URL` and `SUPABASE_KEY`

5. Deploy! Your site will be live in seconds.

## Database Schema

### Books Table
- `id` - Primary key
- `title` - Book title
- `author` - Author name
- `genre` - Book genre
- `total_copies` - Total number of copies
- `available_copies` - Currently available copies
- `created_at`, `updated_at` - Timestamps

### Issued Books Table
- `id` - Primary key
- `book_id` - Foreign key to books
- `student_name` - Student name
- `issue_date` - Date of issue
- `due_date` - Return due date
- `return_date` - Actual return date (null if not returned)
- `status` - 'issued' or 'returned'

### Students Table
- `id` - Primary key
- `name` - Student name
- `class` - Class/Grade
- `roll_number` - Unique roll number

## File Handling

All actions (add, issue, return, delete) are logged to `logs/actions.txt`:

```
[2024-01-15 10:30:45] ADD_BOOK: 'The Great Gatsby' by F. Scott Fitzgerald (Fiction) - 3 copies
[2024-01-15 10:35:20] ISSUE_BOOK: 'The Great Gatsby' issued to Rahul Sharma (Due: 2024-01-29)
[2024-01-15 11:00:15] RETURN_BOOK: 'The Great Gatsby' returned by Rahul Sharma
[2024-01-15 11:05:30] DELETE_BOOK: 'Old Book Title' by Author Name (ID: 5)
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| GET | `/api/books` | Get all books |
| POST | `/api/books` | Add new book |
| PUT | `/api/books/:id` | Update book |
| DELETE | `/api/books/:id` | Delete book |
| GET | `/api/books/search` | Search books |
| POST | `/api/issue` | Issue book |
| GET | `/api/issued` | Get issued books |
| POST | `/api/return/:id` | Return book |
| GET | `/api/logs` | Get action logs |

## Usage Guide

### Adding a Book
1. Click **Add Book**
2. Fill in title, author, genre, and number of copies
3. Click **Add Book**
4. Action logged to `actions.txt`

### Issuing a Book
1. Click **Issue Book**
2. Select book from dropdown (only available books shown)
3. Enter student name and number of days
4. Click **Issue Book**
5. Available copies automatically decreased
6. Action logged to `actions.txt`

### Returning a Book
1. Click **Issued Books**
2. Find the issued book
3. Click **Return Book**
4. Available copies automatically increased
5. Action logged to `actions.txt`

### Searching Books
1. Click **Search**
2. Enter search term
3. Select search type (All/Title/Author/Genre)
4. Click **Search**
5. Results displayed below

### Viewing Logs
1. Click **View Logs**
2. See all actions with timestamps
3. Last 100 logs displayed

## Computer Science Concepts Covered

This project demonstrates:

1. **Database Management** - SQL queries, CRUD operations, foreign keys
2. **File Handling** - Reading/writing to text files with timestamps
3. **Web Development** - HTML, CSS, JavaScript, REST API
4. **Backend Programming** - Python Flask server, API endpoints
5. **Data Structures** - JSON, dictionaries, lists
6. **Error Handling** - Try-catch blocks, validation
7. **Date/Time Operations** - Issue dates, due dates, timestamps

## Troubleshooting

**Issue:** Application not connecting to Supabase
- **Solution:** Check your `.env` file has correct credentials

**Issue:** Logs not being created
- **Solution:** Ensure `logs/` directory exists and has write permissions

**Issue:** Books not displaying
- **Solution:** Make sure you ran `schema.sql` in Supabase SQL Editor

**Issue:** Deployment fails on Vercel
- **Solution:** Ensure environment variables are set in Vercel dashboard

## License

This project is created for educational purposes (Class 12 Computer Science Exhibition).

## Credits

Created by: [Your Name]
Class: 12 [Section]
School: [Your School Name]
Year: 2024-2025

---

**Made with ❤️ for Computer Science Exhibition Project**
