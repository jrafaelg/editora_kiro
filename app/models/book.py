"""
Book model for the Book Organizer application.
"""
import uuid
from sqlalchemy import String, Integer, ForeignKey, Table, Column
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List
from .base import BaseModel


# Association table for many-to-many relationship between Book and Author
book_authors = Table(
    'book_authors',
    BaseModel.metadata,
    Column('book_id', UUID(as_uuid=True), ForeignKey('books.id'), primary_key=True),
    Column('author_id', UUID(as_uuid=True), ForeignKey('authors.id'), primary_key=True)
)


class Book(BaseModel):
    """
    Book model representing books in the collection.
    
    Attributes:
        title: Book title (required, max 200 characters)
        publication_year: Year of publication (required, integer)
        isbn: ISBN number (optional, max 20 characters)
        publisher_id: Foreign key reference to Publisher (required)
    """
    __tablename__ = 'books'
    
    # Required fields
    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        comment="Book title"
    )
    
    publication_year: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        comment="Year of publication"
    )
    
    publisher_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey('publishers.id'),
        nullable=False,
        comment="Foreign key reference to Publisher"
    )
    
    # Optional fields
    isbn: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
        comment="ISBN number"
    )
    
    # Relationships using SQLAlchemy 2.x syntax
    authors: Mapped[List["Author"]] = relationship(
        "Author",
        secondary=book_authors,
        back_populates="books"
    )
    
    publisher: Mapped["Publisher"] = relationship(
        "Publisher",
        back_populates="books"
    )
    
    def __repr__(self) -> str:
        """String representation of the Book."""
        return f"<Book(id={self.id}, title='{self.title}')>"
    
    def __str__(self) -> str:
        """Human-readable string representation."""
        return self.title