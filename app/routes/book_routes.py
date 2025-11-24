"""
Book routes for the Book Organizer application.
"""
from flask import render_template_string
from app.routes import main

@main.route('/')
def index():
    """Home page route."""
    return render_template_string('''
    <html>
    <head><title>Book Organizer</title></head>
    <body>
        <h1>Book Organizer</h1>
        <p>Welcome to your personal book collection manager!</p>
        <nav>
            <a href="/">Home</a> |
            <a href="/books">Books</a> |
            <a href="/authors">Authors</a> |
            <a href="/publishers">Publishers</a>
        </nav>
    </body>
    </html>
    ''')