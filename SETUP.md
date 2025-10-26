# Quick Setup Guide

## Step-by-Step Setup for Exhibition

### Part 1: Supabase Database Setup (5 minutes)

1. **Create Supabase Account**
   - Visit: https://supabase.com
   - Click "Start your project"
   - Sign up with GitHub or email

2. **Create New Project**
   - Click "New Project"
   - Choose organization (create one if first time)
   - Enter project details:
     - Name: `library-management`
     - Database Password: (create a strong password)
     - Region: Choose closest to you
   - Click "Create new project"
   - Wait 1-2 minutes for setup

3. **Set Up Database**
   - Click "SQL Editor" in sidebar
   - Click "New Query"
   - Open `schema.sql` file from project
   - Copy ALL content and paste in SQL Editor
   - Click "Run" (or press Ctrl+Enter)
   - You should see "Success" message

4. **Get API Credentials**
   - Click "Settings" (gear icon) in sidebar
   - Click "API" under Project Settings
   - Copy two values:
     - **Project URL** (looks like: https://xxxxx.supabase.co)
     - **anon/public key** (long string under "Project API keys")
   - Keep these safe - you'll need them next!

### Part 2: Local Setup (5 minutes)

1. **Open Project Folder**
   - Open folder: `library_management_system`

2. **Create Environment File**
   - Find file: `.env.example`
   - Copy it and rename to: `.env`
   - Open `.env` in any text editor
   - Replace with your Supabase credentials:
   ```
   SUPABASE_URL=https://xxxxx.supabase.co
   SUPABASE_KEY=your_long_anon_key_here
   ```
   - Save the file

3. **Install Python Packages**
   - Open Command Prompt/Terminal in project folder
   - Run:
   ```bash
   pip install -r requirements.txt
   ```
   - Wait for installation (30 seconds)

4. **Run the Application**
   - In same terminal, run:
   ```bash
   python api/app.py
   ```
   - You should see:
   ```
   * Running on http://127.0.0.1:5000
   ```

5. **Test the Application**
   - Open browser
   - Visit: http://localhost:5000
   - You should see the Library Management System!
   - Try clicking "View Books" - you should see 5 sample books

### Part 3: Deploy to Vercel (10 minutes)

1. **Create GitHub Repository**
   - Go to: https://github.com
   - Click "New repository"
   - Name: `library-management-system`
   - Make it public
   - Click "Create repository"

2. **Push Code to GitHub**
   - In your project terminal, run:
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Library Management System"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/library-management-system.git
   git push -u origin main
   ```
   - Replace `YOUR_USERNAME` with your GitHub username

3. **Deploy on Vercel**
   - Go to: https://vercel.com
   - Click "Sign Up" → "Continue with GitHub"
   - Authorize Vercel
   - Click "Add New..." → "Project"
   - Find your `library-management-system` repository
   - Click "Import"

4. **Add Environment Variables**
   - Before deploying, expand "Environment Variables"
   - Add two variables:
     - Key: `SUPABASE_URL`, Value: (your Supabase URL)
     - Key: `SUPABASE_KEY`, Value: (your Supabase key)
   - Click "Deploy"
   - Wait 1-2 minutes

5. **Your Site is Live!**
   - Vercel will show your live URL
   - Example: `https://library-management-system-xxx.vercel.app`
   - Click to visit
   - Share this link for exhibition!

## Testing Checklist

Before exhibition, test these:

- ✅ View all books
- ✅ Add a new book
- ✅ Search for a book by title
- ✅ Issue a book to a student
- ✅ View issued books
- ✅ Return a book
- ✅ Delete a book
- ✅ View action logs

## Common Issues & Solutions

### Issue: "Module not found" error
**Solution:** Run `pip install -r requirements.txt` again

### Issue: Can't connect to database
**Solution:**
1. Check `.env` file has correct Supabase credentials
2. Make sure you ran `schema.sql` in Supabase
3. Check if Supabase project is active (not paused)

### Issue: "Address already in use" error
**Solution:** Port 5000 is busy. Either:
- Close other Flask apps
- Or change port in `app.py`: `app.run(debug=True, port=5001)`

### Issue: Logs not appearing
**Solution:**
1. Check if `logs/` folder exists
2. Create it if missing: `mkdir logs`

### Issue: Vercel deployment fails
**Solution:**
1. Make sure environment variables are set in Vercel
2. Check `vercel.json` file exists
3. Ensure `requirements.txt` has all dependencies

## File Structure Overview

```
library_management_system/
├── api/
│   ├── app.py         ← Main Flask server (Backend)
│   └── index.py       ← Vercel entry point
├── public/
│   ├── index.html     ← Main webpage
│   ├── dark.css       ← Dark theme styling
│   └── script.js      ← Frontend logic
├── logs/
│   └── actions.txt    ← Auto-generated action logs
├── .env               ← Your Supabase credentials (CREATE THIS!)
├── schema.sql         ← Database setup script
└── requirements.txt   ← Python packages
```

## Exhibition Demo Script

1. **Introduction** (30 seconds)
   - "This is a Library Management System for schools"
   - "Built with Python, SQL database, and web technologies"

2. **Show Features** (2 minutes)
   - Add a book: "Let me add a new book..."
   - Search: "We can search by title, author, or genre..."
   - Issue: "When a student borrows a book..."
   - Show stock update: "Notice available copies decreased"
   - Return: "When returned, stock automatically updates"

3. **Show Logs** (30 seconds)
   - Click "View Logs"
   - "All actions are logged with timestamps to a text file"

4. **Show Database** (30 seconds)
   - Open Supabase dashboard
   - Show tables: books, issued_books, students
   - "Real SQL database storing all data"

5. **Explain Concepts** (1 minute)
   - Database management (SQL)
   - File handling (actions.txt)
   - Web development (HTML/CSS/JS)
   - Backend API (Python Flask)

## Important Notes

- **DO NOT commit `.env` file** - It's in `.gitignore` for security
- **Keep Supabase credentials private** - Don't share publicly
- **Test before exhibition** - Run through all features
- **Have backup** - Keep Supabase dashboard open during demo

## Need Help?

If something breaks during exhibition:

1. **Refresh the page** - Solves 50% of issues
2. **Check Supabase** - Make sure project is active
3. **Check logs** - Look at terminal for error messages
4. **Restart server** - Stop (Ctrl+C) and run `python api/app.py` again

Good luck with your exhibition! 🎓📚
