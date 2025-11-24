"""
Publisher model for the Book Organizer application.
"""
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List
from .base import BaseModel


class Publisher(BaseModel):
    """
    Publisher model representing publishing companies.
    
    Attributes:
        name: Publisher name (required, max 100 characters)
        address: Physical address (optional, text field)
        website: Company website URL (optional, max 200 characters)
    """
    __tablename__ = 'publishers'
    
    # Required fields
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Publisher name"
    )
    
    # Optional fields
    address: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        comment="Physical address"
    )
    
    website: Mapped[Optional[str]] = mapped_column(
        String(200),
        nullable=True,
        comment="Company website URL"
    )
    
    # Relationships
    books: Mapped[List["Book"]] = relationship(
        "Book", 
        back_populates="publisher"
    )
    
    def __repr__(self) -> str:
        """String representation of the Publisher."""
        return f"<Publisher(id={self.id}, name='{self.name}')>"
    
    def __str__(self) -> str:
        """Human-readable string representation."""
        return self.name