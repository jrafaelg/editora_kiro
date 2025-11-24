"""
Routes package for Book Organizer.
"""
from flask import Blueprint

main = Blueprint('main', __name__)

from app.routes import book_routes, author_routes, publisher_routes