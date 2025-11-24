"""
Database configuration and session management for Book Organizer.

This module provides SQLAlchemy 2.x engine and session management with proper
error handling and connection management.
"""
import os
import logging
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.exc import SQLAlchemyError
from contextlib import contextmanager
from typing import Generator

from app.models.base import Base

# Configure logging
logger = logging.getLogger(__name__)

# Global variables for engine and session factory
engine = None
SessionLocal = None


def init_database(app=None, database_url=None):
    """
    Initialize database engine and session factory.
    
    Args:
        app: Flask application instance (optional)
        database_url: Database URL string (optional, defaults to env var)
    
    Returns:
        tuple: (engine, SessionLocal) for database operations
    
    Raises:
        ValueError: If no database URL is provided
        SQLAlchemyError: If database connection fails
    """
    global engine, SessionLocal
    
    # Get database URL from parameter, app config, or environment
    if database_url:
        db_url = database_url
    elif app and 'DATABASE_URL' in app.config:
        db_url = app.config['DATABASE_URL']
    else:
        db_url = os.environ.get('DATABASE_URL')
    
    if not db_url:
        raise ValueError("DATABASE_URL must be provided via parameter, app config, or environment variable")
    
    try:
        # Create engine with SQLAlchemy 2.x configuration
        engine = create_engine(
            db_url,
            echo=os.environ.get('SQLALCHEMY_ECHO', 'False').lower() == 'true',
            pool_pre_ping=True,  # Verify connections before use
            pool_recycle=3600,   # Recycle connections after 1 hour
        )
        
        # Configure SQLite-specific settings if using SQLite
        if db_url.startswith('sqlite'):
            @event.listens_for(engine, "connect")
            def set_sqlite_pragma(dbapi_connection, connection_record):
                """Enable foreign key constraints for SQLite."""
                cursor = dbapi_connection.cursor()
                cursor.execute("PRAGMA foreign_keys=ON")
                cursor.close()
        
        # Create session factory
        SessionLocal = sessionmaker(
            bind=engine,
            autocommit=False,
            autoflush=False,
            expire_on_commit=False
        )
        
        logger.info(f"Database initialized successfully with URL: {db_url}")
        return engine, SessionLocal
        
    except SQLAlchemyError as e:
        logger.error(f"Failed to initialize database: {e}")
        raise


def create_tables():
    """
    Create all database tables using SQLAlchemy metadata.
    
    Raises:
        SQLAlchemyError: If table creation fails
        RuntimeError: If database is not initialized
    """
    if engine is None:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    try:
        # Import all models to ensure they are registered with Base.metadata
        from app.models import Author, Publisher, Book, book_authors
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully")
        
    except SQLAlchemyError as e:
        logger.error(f"Failed to create database tables: {e}")
        raise


def drop_tables():
    """
    Drop all database tables. Use with caution!
    
    Raises:
        SQLAlchemyError: If table dropping fails
        RuntimeError: If database is not initialized
    """
    if engine is None:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    try:
        Base.metadata.drop_all(bind=engine)
        logger.info("Database tables dropped successfully")
        
    except SQLAlchemyError as e:
        logger.error(f"Failed to drop database tables: {e}")
        raise


@contextmanager
def get_db_session() -> Generator[Session, None, None]:
    """
    Context manager for database sessions with automatic cleanup.
    
    Yields:
        Session: SQLAlchemy session for database operations
    
    Raises:
        RuntimeError: If database is not initialized
        SQLAlchemyError: If session creation or operation fails
    
    Example:
        with get_db_session() as session:
            user = session.get(User, user_id)
            session.commit()
    """
    if SessionLocal is None:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        logger.error(f"Database session error: {e}")
        raise
    finally:
        session.close()


def get_session() -> Session:
    """
    Get a new database session. Remember to close it manually!
    
    Returns:
        Session: SQLAlchemy session for database operations
    
    Raises:
        RuntimeError: If database is not initialized
    
    Note:
        Prefer using get_db_session() context manager for automatic cleanup.
    """
    if SessionLocal is None:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    
    return SessionLocal()


def check_database_connection() -> bool:
    """
    Check if database connection is working.
    
    Returns:
        bool: True if connection is successful, False otherwise
    """
    if engine is None:
        return False
    
    try:
        from sqlalchemy import text
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return True
    except Exception as e:
        logger.error(f"Database connection check failed: {e}")
        return False