"""
Author model for the Book Organizer application.
"""
from datetime import date
from sqlalchemy import String, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List
from .base import BaseModel


class Author(BaseModel):
    """
    Author model representing book authors.
    
    Attributes:
        name: Author's full name (required, max 100 characters)
        date_of_birth: Author's birth date (optional)
        email: Contact email address (optional, max 120 characters)
        website: Personal/professional website URL (optional, max 200 characters)
    """
    __tablename__ = 'authors'
    
    # Required fields
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Author's full name"
    )
    
    # Optional fields
    date_of_birth: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
        comment="Author's birth date"
    )
    
    email: Mapped[Optional[str]] = mapped_column(
        String(120),
        nullable=True,
        comment="Contact email address"
    )
    
    website: Mapped[Optional[str]] = mapped_column(
        String(200),
        nullable=True,
        comment="Personal/professional website URL"
    )
    
    # Relationships
    books: Mapped[List["Book"]] = relationship(
        "Book", 
        secondary="book_authors", 
        back_populates="authors"
    )
    
    def __repr__(self) -> str:
        """String representation of the Author."""
        return f"<Author(id={self.id}, name='{self.name}')>"
    
    def __str__(self) -> str:
        """Human-readable string representation."""
        return self.name