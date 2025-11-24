"""
Forms package for Book Organizer application.

This package contains all Flask-WTF forms for handling user input and validation.
"""
from .author import AuthorForm
from .publisher import PublisherForm
from .book import BookForm

__all__ = [
    'AuthorForm',
    'PublisherForm',
    'BookForm'
]