#!/usr/bin/env python3
"""
Database initialization script for Book Organizer.

This script creates the database tables and optionally seeds them with sample data.
Run this script after setting up the virtual environment and installing dependencies.

Usage:
    python init_db.py              # Create tables only
    python init_db.py --seed       # Create tables and add sample data
    python init_db.py --reset      # Drop existing tables, create new ones
    python init_db.py --reset --seed  # Full reset with sample data
"""
import argparse
import sys
import os
from datetime import date
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import init_database, create_tables, drop_tables, get_db_session, check_database_connection
from app.models import Author, Publisher, Book


def create_sample_data():
    """Create sample data for testing and development."""
    print("Creating sample data...")
    
    try:
        with get_db_session() as session:
            # Create sample authors
            authors_data = [
                {
                    'name': 'Machado de Assis',
                    'date_of_birth': date(1839, 6, 21),
                    'email': None,
                    'website': None
                },
                {
                    'name': 'Clarice Lispector',
                    'date_of_birth': date(1920, 12, 10),
                    'email': None,
                    'website': None
                },
                {
                    'name': 'Paulo Coelho',
                    'date_of_birth': date(1947, 8, 24),
                    'email': 'contato@paulocoelho.com',
                    'website': 'https://paulocoelho.com'
                },
                {
                    'name': 'Jorge Amado',
                    'date_of_birth': date(1912, 8, 10),
                    'email': None,
                    'website': None
                }
            ]
            
            authors = []
            for author_data in authors_data:
                author = Author(**author_data)
                session.add(author)
                authors.append(author)
            
            session.flush()  # Flush to get IDs
            
            # Create sample publishers
            publishers_data = [
                {
                    'name': 'Companhia das Letras',
                    'address': 'Rua Bandeira Paulista, 702, São Paulo, SP',
                    'website': 'https://www.companhiadasletras.com.br'
                },
                {
                    'name': 'Editora Record',
                    'address': 'Rua Argentina, 171, Rio de Janeiro, RJ',
                    'website': 'https://www.record.com.br'
                },
                {
                    'name': 'Editora Globo',
                    'address': 'Rua Padre Adelino, 758, São Paulo, SP',
                    'website': 'https://www.globolivros.com.br'
                }
            ]
            
            publishers = []
            for publisher_data in publishers_data:
                publisher = Publisher(**publisher_data)
                session.add(publisher)
                publishers.append(publisher)
            
            session.flush()  # Flush to get IDs
            
            # Create sample books
            books_data = [
                {
                    'title': 'Dom Casmurro',
                    'publication_year': 1899,
                    'isbn': '978-85-359-0277-5',
                    'publisher': publishers[0],  # Companhia das Letras
                    'authors': [authors[0]]  # Machado de Assis
                },
                {
                    'title': 'A Hora da Estrela',
                    'publication_year': 1977,
                    'isbn': '978-85-325-2187-4',
                    'publisher': publishers[1],  # Editora Record
                    'authors': [authors[1]]  # Clarice Lispector
                },
                {
                    'title': 'O Alquimista',
                    'publication_year': 1988,
                    'isbn': '978-85-250-3943-5',
                    'publisher': publishers[2],  # Editora Globo
                    'authors': [authors[2]]  # Paulo Coelho
                },
                {
                    'title': 'Gabriela, Cravo e Canela',
                    'publication_year': 1958,
                    'isbn': '978-85-359-0156-3',
                    'publisher': publishers[0],  # Companhia das Letras
                    'authors': [authors[3]]  # Jorge Amado
                },
                {
                    'title': 'Memorial de Aires',
                    'publication_year': 1908,
                    'isbn': '978-85-359-0278-2',
                    'publisher': publishers[0],  # Companhia das Letras
                    'authors': [authors[0]]  # Machado de Assis
                }
            ]
            
            for book_data in books_data:
                book = Book(
                    title=book_data['title'],
                    publication_year=book_data['publication_year'],
                    isbn=book_data['isbn'],
                    publisher_id=book_data['publisher'].id
                )
                # Add authors to the book
                for author in book_data['authors']:
                    book.authors.append(author)
                
                session.add(book)
            
            session.commit()
            print(f"Sample data created successfully:")
            print(f"  - {len(authors)} authors")
            print(f"  - {len(publishers)} publishers")
            print(f"  - {len(books_data)} books")
            
    except Exception as e:
        print(f"Error creating sample data: {e}")
        raise


def main():
    """Main function to handle command line arguments and execute database operations."""
    parser = argparse.ArgumentParser(description='Initialize Book Organizer database')
    parser.add_argument('--seed', action='store_true', help='Add sample data after creating tables')
    parser.add_argument('--reset', action='store_true', help='Drop existing tables before creating new ones')
    
    args = parser.parse_args()
    
    try:
        print("Initializing Book Organizer database...")
        
        # Initialize database connection
        print("Setting up database connection...")
        init_database()
        
        # Check database connection
        if not check_database_connection():
            print("ERROR: Could not connect to database!")
            sys.exit(1)
        
        print("Database connection established successfully")
        
        # Reset database if requested
        if args.reset:
            print("Dropping existing tables...")
            try:
                drop_tables()
                print("Existing tables dropped successfully")
            except Exception as e:
                print(f"Warning: Could not drop tables (they may not exist): {e}")
        
        # Create tables
        print("Creating database tables...")
        create_tables()
        print("Database tables created successfully")
        
        # Add sample data if requested
        if args.seed:
            create_sample_data()
        
        print("\nDatabase initialization completed successfully!")
        print("\nNext steps:")
        print("1. Activate your virtual environment: .venv\\Scripts\\activate (Windows) or source .venv/bin/activate (Linux/Mac)")
        print("2. Run the application: python run.py")
        print("3. Open your browser to: http://127.0.0.1:5000")
        
    except Exception as e:
        print(f"ERROR: Database initialization failed: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()