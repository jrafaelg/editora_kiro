"""
Models package for Book Organizer application.

This package contains all SQLAlchemy models using modern 2.x syntax.
"""
from .base import Base, BaseModel
from .author import Author
from .publisher import Publisher
from .book import Book, book_authors

__all__ = [
    'Base',
    'BaseModel', 
    'Author',
    'Publisher', 
    'Book',
    'book_authors'
]