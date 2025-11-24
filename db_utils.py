#!/usr/bin/env python3
"""
Database utility functions for Book Organizer.

This module provides utility functions for database management and inspection.
"""
import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import init_database, get_db_session
from app.models import Author, Publisher, Book
from sqlalchemy import select, func


def count_records():
    """Count and display the number of records in each table."""
    try:
        init_database()
        
        with get_db_session() as session:
            # Count authors
            author_count = session.execute(
                select(func.count(Author.id)).where(Author.deleted_at.is_(None))
            ).scalar()
            
            # Count publishers
            publisher_count = session.execute(
                select(func.count(Publisher.id)).where(Publisher.deleted_at.is_(None))
            ).scalar()
            
            # Count books
            book_count = session.execute(
                select(func.count(Book.id)).where(Book.deleted_at.is_(None))
            ).scalar()
            
            print("Database Record Counts:")
            print(f"  Authors: {author_count}")
            print(f"  Publishers: {publisher_count}")
            print(f"  Books: {book_count}")
            
    except Exception as e:
        print(f"Error counting records: {e}")


def list_all_books():
    """List all books with their authors and publishers."""
    try:
        init_database()
        
        with get_db_session() as session:
            # Query books with their relationships
            stmt = (
                select(Book, Publisher)
                .join(Publisher, Book.publisher_id == Publisher.id)
                .where(Book.deleted_at.is_(None))
                .where(Publisher.deleted_at.is_(None))
                .order_by(Book.title)
            )
            
            results = session.execute(stmt).all()
            
            if not results:
                print("No books found in the database.")
                return
            
            print("\nBooks in the collection:")
            print("-" * 80)
            
            for book, publisher in results:
                # Get authors for this book
                author_stmt = (
                    select(Author)
                    .join(Book.authors)
                    .where(Book.id == book.id)
                    .where(Author.deleted_at.is_(None))
                )
                authors = session.execute(author_stmt).scalars().all()
                author_names = [author.name for author in authors]
                
                print(f"Title: {book.title}")
                print(f"Authors: {', '.join(author_names) if author_names else 'Unknown'}")
                print(f"Publisher: {publisher.name}")
                print(f"Year: {book.publication_year}")
                if book.isbn:
                    print(f"ISBN: {book.isbn}")
                print("-" * 80)
                
    except Exception as e:
        print(f"Error listing books: {e}")


def list_authors():
    """List all authors with their book counts."""
    try:
        init_database()
        
        with get_db_session() as session:
            # Query authors
            stmt = (
                select(Author)
                .where(Author.deleted_at.is_(None))
                .order_by(Author.name)
            )
            
            authors = session.execute(stmt).scalars().all()
            
            if not authors:
                print("No authors found in the database.")
                return
            
            print("\nAuthors in the collection:")
            print("-" * 60)
            
            for author in authors:
                # Count books for this author
                book_count_stmt = (
                    select(func.count(Book.id))
                    .join(Book.authors)
                    .where(Author.id == author.id)
                    .where(Book.deleted_at.is_(None))
                )
                book_count = session.execute(book_count_stmt).scalar()
                
                print(f"Name: {author.name}")
                if author.date_of_birth:
                    print(f"Birth Date: {author.date_of_birth}")
                if author.email:
                    print(f"Email: {author.email}")
                if author.website:
                    print(f"Website: {author.website}")
                print(f"Books: {book_count}")
                print("-" * 60)
                
    except Exception as e:
        print(f"Error listing authors: {e}")


def main():
    """Main function to demonstrate database utilities."""
    print("Book Organizer Database Utilities")
    print("=" * 40)
    
    # Count records
    count_records()
    
    # List authors
    list_authors()
    
    # List books
    list_all_books()


if __name__ == '__main__':
    main()