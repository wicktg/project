# Complete Supabase Setup Guide

## Step 1: Create Supabase Account & Project

1. **Go to**: https://supabase.com
2. Click **"Start your project"**
3. Sign up with GitHub or Email
4. Once logged in, click **"New Project"**

### Project Details:
- **Organization**: Create new or select existing
- **Name**: `library-management`
- **Database Password**: Create a strong password (SAVE THIS!)
- **Region**: Choose closest to your location (e.g., Southeast Asia)
- **Pricing Plan**: Free

5. Click **"Create new project"**
6. Wait 2-3 minutes for setup to complete

## Step 2: Run Database Schema

1. In your project dashboard, click **"SQL Editor"** in left sidebar
2. Click **"New Query"** button
3. Copy EVERYTHING from your `schema.sql` file
4. Paste it into the SQL editor
5. Click **"Run"** button (or press Ctrl+Enter)
6. You should see: **"Success. No rows returned"**
7. Click on **"Table Editor"** in left sidebar to verify tables were created:
   - You should see: `books`, `students`, `issued_books`
   - Click on `books` table - you should see 5 sample books

## Step 3: Get API Credentials

1. Click **⚙️ Settings** icon in left sidebar
2. Click **"API"** under Project Settings
3. You'll see two important values:

### Copy These:

**A. Project URL**
```
https://xxxxxxxxxxxx.supabase.co
```
Location: Under "Config" section → "URL"

**B. anon/public Key**
```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6I...
```
Location: Under "Project API keys" → look for "anon public" key

## Step 4: Update .env File

1. Open your `.env` file in the project root
2. Replace with your ACTUAL credentials:

```env
SUPABASE_URL=https://your-actual-project-id.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.your-actual-full-key-here
```

**IMPORTANT**:
- The key is VERY long (200+ characters) - copy the ENTIRE thing
- Don't add any extra text or spaces
- Don't add quotes around the values

## Step 5: Test Connection

1. Make sure you saved the `.env` file
2. Open terminal in your project folder
3. Run:
   ```bash
   python api/app.py
   ```
4. You should see:
   ```
   * Running on http://127.0.0.1:5000
   ```
5. Open browser: http://localhost:5000
6. Click "View Books" - you should see 5 sample books!

## Troubleshooting

### Still getting "Invalid API key" error?

**Check these:**
1. ✅ Did you copy the ENTIRE anon public key? (It's very long!)
2. ✅ Is there any extra text in your `.env` file?
3. ✅ Did you save the `.env` file after editing?
4. ✅ Did you restart the Flask app after changing `.env`?

**To verify your .env file:**
1. Open `.env` file
2. Check:
   - Line 1: `SUPABASE_URL=https://something.supabase.co` (no quotes)
   - Line 2: `SUPABASE_KEY=eyJ...` (very long, no quotes)
   - No extra text, spaces, or comments

### How to restart the app:
1. Press `Ctrl+C` in the terminal running Flask
2. Run again: `python api/app.py`

### Verify in Supabase Dashboard:
1. Go to your Supabase project
2. Click "Table Editor"
3. Click "books" table
4. You should see the 5 sample books
5. If you don't see them, run the `schema.sql` script again

## What Your Credentials Should Look Like

### ✅ CORRECT Format:
```env
SUPABASE_URL=https://khiaqxaicsgzdsecepdb.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImtoaWFxeGFpY3NnemRzZWNlcGRiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjE1MDEyOTcsImV4cCI6MjA3NzA3NzI5N30.SP5W_FqxLG1LfQcYMWyaA3TTWNmA8ltfXoLOl54dq2c
```

### ❌ INCORRECT Formats:
```env
# Wrong - has quotes
SUPABASE_URL="https://xxx.supabase.co"

# Wrong - incomplete key
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9

# Wrong - has extra text
SUPABASE_KEY=eyJ...your_key_here

# Wrong - has comments
SUPABASE_URL=https://xxx.supabase.co  # my project url
```

## Need More Help?

If you're still stuck:
1. Double-check you're copying from the correct place in Supabase
2. Make sure your Supabase project is not paused (free tier pauses after inactivity)
3. Try creating a new API key in Supabase Settings → API
4. Make sure you ran the `schema.sql` script successfully

Once you see the books loading in the browser, you're all set! 🎉
