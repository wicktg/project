from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from dotenv import load_dotenv
from supabase import create_client, Client
from datetime import datetime, timedelta
import traceback

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder='../public', static_url_path='')
CORS(app)

# Initialize Supabase client
supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")

if not supabase_url or not supabase_key:
    print("Warning: Supabase credentials not found. Please set SUPABASE_URL and SUPABASE_KEY in .env file")
    supabase: Client = None
else:
    supabase: Client = create_client(supabase_url, supabase_key)

# File handling - log actions
LOGS_DIR = "logs"
ACTIONS_LOG = os.path.join(LOGS_DIR, "actions.txt")

def ensure_logs_directory():
    """Create logs directory if it doesn't exist"""
    if not os.path.exists(LOGS_DIR):
        os.makedirs(LOGS_DIR)

def log_action(action_type, details):
    """Log an action to actions.txt with timestamp"""
    ensure_logs_directory()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {action_type}: {details}\n"

    try:
        with open(ACTIONS_LOG, "a", encoding="utf-8") as f:
            f.write(log_entry)
    except Exception as e:
        print(f"Error logging action: {str(e)}")

# Serve frontend
@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

# Health check
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "message": "Library Management System API is running"})

# Books endpoints
@app.route('/api/books', methods=['GET'])
def get_books():
    try:
        response = supabase.table('books').select('*').order('id').execute()
        return jsonify({"success": True, "data": response.data})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/books/search', methods=['GET'])
def search_books():
    try:
        query = request.args.get('q', '').lower()
        search_type = request.args.get('type', 'all')  # all, title, author, genre

        if not query:
            return jsonify({"success": False, "error": "Search query is required"}), 400

        # Get all books and filter in Python (simple approach for school project)
        response = supabase.table('books').select('*').execute()
        books = response.data

        filtered_books = []
        for book in books:
            if search_type == 'title' and query in book['title'].lower():
                filtered_books.append(book)
            elif search_type == 'author' and query in book['author'].lower():
                filtered_books.append(book)
            elif search_type == 'genre' and query in book['genre'].lower():
                filtered_books.append(book)
            elif search_type == 'all' and (query in book['title'].lower() or
                                           query in book['author'].lower() or
                                           query in book['genre'].lower()):
                filtered_books.append(book)

        log_action("SEARCH", f"Query: '{query}', Type: {search_type}, Results: {len(filtered_books)}")
        return jsonify({"success": True, "data": filtered_books})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/books', methods=['POST'])
def add_book():
    try:
        data = request.json
        title = data.get('title')
        author = data.get('author')
        genre = data.get('genre')
        total_copies = data.get('total_copies', 1)

        if not all([title, author, genre]):
            return jsonify({"success": False, "error": "Title, author, and genre are required"}), 400

        book_data = {
            "title": title,
            "author": author,
            "genre": genre,
            "total_copies": total_copies,
            "available_copies": total_copies
        }

        response = supabase.table('books').insert(book_data).execute()

        log_action("ADD_BOOK", f"'{title}' by {author} ({genre}) - {total_copies} copies")
        return jsonify({"success": True, "data": response.data[0], "message": "Book added successfully"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    try:
        data = request.json
        update_data = {}

        if 'title' in data:
            update_data['title'] = data['title']
        if 'author' in data:
            update_data['author'] = data['author']
        if 'genre' in data:
            update_data['genre'] = data['genre']
        if 'total_copies' in data:
            update_data['total_copies'] = data['total_copies']

        if not update_data:
            return jsonify({"success": False, "error": "No data to update"}), 400

        update_data['updated_at'] = datetime.now().isoformat()

        response = supabase.table('books').update(update_data).eq('id', book_id).execute()

        if not response.data:
            return jsonify({"success": False, "error": "Book not found"}), 404

        log_action("UPDATE_BOOK", f"Book ID {book_id} updated: {update_data}")
        return jsonify({"success": True, "data": response.data[0], "message": "Book updated successfully"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    try:
        # Get book details before deleting
        book_response = supabase.table('books').select('*').eq('id', book_id).execute()
        if not book_response.data:
            return jsonify({"success": False, "error": "Book not found"}), 404

        book = book_response.data[0]

        # Delete the book
        supabase.table('books').delete().eq('id', book_id).execute()

        log_action("DELETE_BOOK", f"'{book['title']}' by {book['author']} (ID: {book_id})")
        return jsonify({"success": True, "message": "Book deleted successfully"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# Issue book endpoints
@app.route('/api/issue', methods=['POST'])
def issue_book():
    try:
        data = request.json
        book_id = data.get('book_id')
        student_name = data.get('student_name')
        days = data.get('days', 14)  # Default 14 days

        if not all([book_id, student_name]):
            return jsonify({"success": False, "error": "Book ID and student name are required"}), 400

        # Check if book is available
        book_response = supabase.table('books').select('*').eq('id', book_id).execute()
        if not book_response.data:
            return jsonify({"success": False, "error": "Book not found"}), 404

        book = book_response.data[0]

        if book['available_copies'] <= 0:
            return jsonify({"success": False, "error": "No copies available"}), 400

        # Calculate dates
        issue_date = datetime.now().date()
        due_date = issue_date + timedelta(days=days)

        # Create issue record
        issue_data = {
            "book_id": book_id,
            "student_id": None,  # Can be linked if student exists
            "student_name": student_name,
            "issue_date": issue_date.isoformat(),
            "due_date": due_date.isoformat(),
            "status": "issued"
        }

        issue_response = supabase.table('issued_books').insert(issue_data).execute()

        # Update available copies
        new_available = book['available_copies'] - 1
        supabase.table('books').update({"available_copies": new_available}).eq('id', book_id).execute()

        log_action("ISSUE_BOOK", f"'{book['title']}' issued to {student_name} (Due: {due_date})")

        return jsonify({
            "success": True,
            "data": issue_response.data[0],
            "message": f"Book issued successfully. Due date: {due_date}"
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/issued', methods=['GET'])
def get_issued_books():
    try:
        response = supabase.table('issued_books').select('*, books(title, author)').eq('status', 'issued').order('issue_date', desc=True).execute()
        return jsonify({"success": True, "data": response.data})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/return/<int:issue_id>', methods=['POST'])
def return_book(issue_id):
    try:
        # Get issue record
        issue_response = supabase.table('issued_books').select('*, books(title)').eq('id', issue_id).execute()
        if not issue_response.data:
            return jsonify({"success": False, "error": "Issue record not found"}), 404

        issue = issue_response.data[0]

        if issue['status'] == 'returned':
            return jsonify({"success": False, "error": "Book already returned"}), 400

        # Update issue record
        return_date = datetime.now().date()
        supabase.table('issued_books').update({
            "return_date": return_date.isoformat(),
            "status": "returned"
        }).eq('id', issue_id).execute()

        # Update available copies
        book_response = supabase.table('books').select('*').eq('id', issue['book_id']).execute()
        book = book_response.data[0]
        new_available = book['available_copies'] + 1
        supabase.table('books').update({"available_copies": new_available}).eq('id', issue['book_id']).execute()

        book_title = issue['books']['title'] if 'books' in issue else 'Unknown'
        log_action("RETURN_BOOK", f"'{book_title}' returned by {issue['student_name']}")

        return jsonify({"success": True, "message": "Book returned successfully"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# Logs endpoint
@app.route('/api/logs', methods=['GET'])
def get_logs():
    try:
        ensure_logs_directory()
        if os.path.exists(ACTIONS_LOG):
            with open(ACTIONS_LOG, 'r', encoding='utf-8') as f:
                logs = f.readlines()
            # Return last 100 logs
            return jsonify({"success": True, "data": logs[-100:]})
        else:
            return jsonify({"success": True, "data": []})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
