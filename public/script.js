const API_BASE = window.location.origin + '/api';

// Show/hide sections
function showSection(section) {
    document.querySelectorAll('.section').forEach(sec => sec.style.display = 'none');
    document.getElementById(`${section}-section`).style.display = 'block';

    // Load data based on section
    if (section === 'books') {
        loadBooks();
    } else if (section === 'issue') {
        loadBooksForIssue();
    } else if (section === 'issued') {
        loadIssuedBooks();
    } else if (section === 'logs') {
        loadLogs();
    }
}

// Show message
function showMessage(message, type = 'success') {
    const messageDiv = document.getElementById('message');
    messageDiv.textContent = message;
    messageDiv.className = `message ${type}`;
    setTimeout(() => {
        messageDiv.style.display = 'none';
    }, 5000);
}

// Load all books
async function loadBooks() {
    try {
        const response = await fetch(`${API_BASE}/books`);
        const result = await response.json();

        if (result.success) {
            displayBooks(result.data);
        } else {
            showMessage(result.error || 'Failed to load books', 'error');
        }
    } catch (error) {
        showMessage('Error loading books', 'error');
    }
}

// Display books
function displayBooks(books) {
    const booksList = document.getElementById('books-list');

    if (books.length === 0) {
        booksList.innerHTML = '<p>No books found.</p>';
        return;
    }

    booksList.innerHTML = books.map(book => `
        <div class="card">
            <h3>${book.title}</h3>
            <p><strong>Author:</strong> ${book.author}</p>
            <p><strong>Genre:</strong> ${book.genre}</p>
            <p><strong>Total Copies:</strong> ${book.total_copies}</p>
            <p><strong>Available:</strong> ${book.available_copies}
                <span class="status-badge ${book.available_copies > 0 ? 'status-available' : 'status-unavailable'}">
                    ${book.available_copies > 0 ? 'Available' : 'Out of Stock'}
                </span>
            </p>
            <div class="card-actions">
                <button class="btn btn-small btn-danger" onclick="deleteBook(${book.id}, '${book.title}')">Delete</button>
            </div>
        </div>
    `).join('');
}

// Add book form handler
document.getElementById('add-book-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    const title = document.getElementById('title').value;
    const author = document.getElementById('author').value;
    const genre = document.getElementById('genre').value;
    const copies = parseInt(document.getElementById('copies').value);

    try {
        const response = await fetch(`${API_BASE}/books`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title, author, genre, total_copies: copies })
        });

        const result = await response.json();

        if (result.success) {
            showMessage(result.message || 'Book added successfully');
            document.getElementById('add-book-form').reset();
        } else {
            showMessage(result.error || 'Failed to add book', 'error');
        }
    } catch (error) {
        showMessage('Error adding book', 'error');
    }
});

// Delete book
async function deleteBook(id, title) {
    if (!confirm(`Are you sure you want to delete "${title}"?`)) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/books/${id}`, {
            method: 'DELETE'
        });

        const result = await response.json();

        if (result.success) {
            showMessage(result.message || 'Book deleted successfully');
            loadBooks();
        } else {
            showMessage(result.error || 'Failed to delete book', 'error');
        }
    } catch (error) {
        showMessage('Error deleting book', 'error');
    }
}

// Search books
async function searchBooks() {
    const query = document.getElementById('search-query').value.trim();
    const type = document.getElementById('search-type').value;

    if (!query) {
        showMessage('Please enter a search term', 'error');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/books/search?q=${encodeURIComponent(query)}&type=${type}`);
        const result = await response.json();

        if (result.success) {
            displaySearchResults(result.data);
            if (result.data.length === 0) {
                showMessage('No books found matching your search', 'error');
            }
        } else {
            showMessage(result.error || 'Search failed', 'error');
        }
    } catch (error) {
        showMessage('Error searching books', 'error');
    }
}

// Display search results
function displaySearchResults(books) {
    const searchResults = document.getElementById('search-results');

    if (books.length === 0) {
        searchResults.innerHTML = '<p>No books found.</p>';
        return;
    }

    searchResults.innerHTML = books.map(book => `
        <div class="card">
            <h3>${book.title}</h3>
            <p><strong>Author:</strong> ${book.author}</p>
            <p><strong>Genre:</strong> ${book.genre}</p>
            <p><strong>Available:</strong> ${book.available_copies}/${book.total_copies}</p>
        </div>
    `).join('');
}

// Load books for issue dropdown
async function loadBooksForIssue() {
    try {
        const response = await fetch(`${API_BASE}/books`);
        const result = await response.json();

        if (result.success) {
            const bookSelect = document.getElementById('book-select');
            const availableBooks = result.data.filter(book => book.available_copies > 0);

            bookSelect.innerHTML = '<option value="">-- Select Book --</option>' +
                availableBooks.map(book =>
                    `<option value="${book.id}">${book.title} - ${book.author} (Available: ${book.available_copies})</option>`
                ).join('');
        }
    } catch (error) {
        showMessage('Error loading books', 'error');
    }
}

// Issue book form handler
document.getElementById('issue-book-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    const bookId = document.getElementById('book-select').value;
    const studentName = document.getElementById('student-name').value;
    const days = parseInt(document.getElementById('days').value);

    if (!bookId) {
        showMessage('Please select a book', 'error');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/issue`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ book_id: parseInt(bookId), student_name: studentName, days })
        });

        const result = await response.json();

        if (result.success) {
            showMessage(result.message || 'Book issued successfully');
            document.getElementById('issue-book-form').reset();
            loadBooksForIssue();
        } else {
            showMessage(result.error || 'Failed to issue book', 'error');
        }
    } catch (error) {
        showMessage('Error issuing book', 'error');
    }
});

// Load issued books
async function loadIssuedBooks() {
    try {
        const response = await fetch(`${API_BASE}/issued`);
        const result = await response.json();

        if (result.success) {
            displayIssuedBooks(result.data);
        } else {
            showMessage(result.error || 'Failed to load issued books', 'error');
        }
    } catch (error) {
        showMessage('Error loading issued books', 'error');
    }
}

// Display issued books
function displayIssuedBooks(issuedBooks) {
    const issuedList = document.getElementById('issued-list');

    if (issuedBooks.length === 0) {
        issuedList.innerHTML = '<p>No books currently issued.</p>';
        return;
    }

    issuedList.innerHTML = issuedBooks.map(issue => {
        const bookTitle = issue.books ? issue.books.title : 'Unknown Book';
        const bookAuthor = issue.books ? issue.books.author : 'Unknown Author';
        const dueDate = new Date(issue.due_date);
        const today = new Date();
        const isOverdue = dueDate < today;

        return `
            <div class="card">
                <h3>${bookTitle}</h3>
                <p><strong>Author:</strong> ${bookAuthor}</p>
                <p><strong>Student:</strong> ${issue.student_name}</p>
                <p><strong>Issue Date:</strong> ${new Date(issue.issue_date).toLocaleDateString()}</p>
                <p><strong>Due Date:</strong> ${dueDate.toLocaleDateString()}
                    ${isOverdue ? '<span class="status-badge status-unavailable">Overdue</span>' : ''}
                </p>
                <div class="card-actions">
                    <button class="btn btn-small btn-success" onclick="returnBook(${issue.id})">Return Book</button>
                </div>
            </div>
        `;
    }).join('');
}

// Return book
async function returnBook(issueId) {
    try {
        const response = await fetch(`${API_BASE}/return/${issueId}`, {
            method: 'POST'
        });

        const result = await response.json();

        if (result.success) {
            showMessage(result.message || 'Book returned successfully');
            loadIssuedBooks();
        } else {
            showMessage(result.error || 'Failed to return book', 'error');
        }
    } catch (error) {
        showMessage('Error returning book', 'error');
    }
}

// Load logs
async function loadLogs() {
    try {
        const response = await fetch(`${API_BASE}/logs`);
        const result = await response.json();

        if (result.success) {
            displayLogs(result.data);
        } else {
            showMessage(result.error || 'Failed to load logs', 'error');
        }
    } catch (error) {
        showMessage('Error loading logs', 'error');
    }
}

// Display logs
function displayLogs(logs) {
    const logsContainer = document.getElementById('logs-container');

    if (logs.length === 0) {
        logsContainer.innerHTML = '<p>No logs available.</p>';
        return;
    }

    logsContainer.innerHTML = logs.reverse().map(log =>
        `<p>${log.trim()}</p>`
    ).join('');
}

// Load books on page load
window.addEventListener('DOMContentLoaded', () => {
    loadBooks();
});
