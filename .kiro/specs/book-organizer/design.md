# Book Organizer Design Document

## Overview

The Book Organizer is a Flask web application that provides a comprehensive digital catalog system for managing personal book collections. The system manages three core entities - books, authors, and publishers - with established relationships between them. The application follows a traditional MVC architecture pattern with Flask serving as the web framework, SQLAlchemy for ORM capabilities, and HTML templates for the user interface.

Use SQLAlchemy 2.x syntax

All UI should be in pt-BR

## Architecture

### System Architecture
The application follows a layered architecture approach:

- **Presentation Layer**: HTML templates with Flask routing for user interaction
- **Business Logic Layer**: Flask route handlers and service functions
- **Data Access Layer**: SQLAlchemy models and database operations
- **Data Storage Layer**: SQLite database for development, easily configurable for production databases

### Technology Stack
- **Backend Framework**: Flask (Python web framework)
- **Database ORM**: SQLAlchemy 2.x for modern database abstraction with new syntax
- **Database**: SQLite for development (configurable for PostgreSQL/MySQL in production)
- **Frontend**: HTML templates with Jinja2 templating engine
- **Form Handling**: Flask-WTF for form validation and CSRF protection
- **Styling**: Basic CSS for clean, functional interface

### SQLAlchemy 2.x Implementation Notes
- **Modern Syntax**: Use `select()`, `insert()`, `update()`, `delete()` functions instead of legacy query methods
- **Session Management**: Utilize `Session.execute()` with explicit SQL statements
- **Relationship Definitions**: Use modern `relationship()` syntax with proper type hints
- **Model Declarations**: Implement using declarative base with modern column definitions

## Components and Interfaces

### Core Models

#### Book Model
- **Purpose**: Represents individual books in the collection
- **Attributes**:
  - `id`: Primary key (Uuid, auto-generated)
  - `title`: Book title (required, string, max 200 characters)
  - `publication_year`: Year of publication (required, integer)
  - `author_id`: Foreign key reference to Author (required)
  - `isbn`: ISBN number (optional)
  - `publisher_id`: Foreign key reference to Publisher (required)
  - `created_at: record creation date
  - `updated_at: record update date
  - `deleted_at: record delete date
- **Relationships**:
  - Many-to-Many with Author (multiple authors can have many books)
  - Many-to-One with Publisher (one publisher can publish many books)

#### Author Model
- **Purpose**: Stores author information and personal details
- **Attributes**:
  - `id`: Primary key (Uuid, auto-generated)
  - `name`: Author's full name (required, string, max 100 characters)
  - `date_of_birth`: Birth date (optional, date)
  - `email`: Contact email (optional, string, max 120 characters)
  - `website`: Personal/professional website URL (optional, string, max 200 characters)
  - `created_at: record creation date
  - `updated_at: record update date
  - `deleted_at: record delete date
- **Relationships**:
  - Many-to-Many with Books (multiple authors can write multiple books)

#### Publisher Model
- **Purpose**: Manages publishing company information
- **Attributes**:
  - `id`: Primary key (Uuid, auto-generated)
  - `name`: Publisher name (required, string, max 100 characters)
  - `address`: Physical address (optional, text)
  - `website`: Company website URL (optional, string, max 200 characters)
  - `created_at: record creation date
  - `updated_at: record update date
  - `deleted_at: record delete date
- **Relationships**:
  - One-to-Many with Books (one publisher can publish multiple books)

### Web Interface Components

#### Navigation System
- **Design Decision**: Simple navigation bar present on all pages
- **Rationale**: Provides consistent access to all major sections (Books, Authors, Publishers)
- **Implementation**: Base template with navigation links, active page highlighting

#### Form Components
- **Book Form**: Title input, author dropdown, publication year input, publisher dropdown
- **Author Form**: Name input, date picker, email input, URL input
- **Publisher Form**: Name input, textarea for address, URL input
- **Design Decision**: Use dropdown selectors for foreign key relationships
- **Rationale**: Ensures data integrity and prevents orphaned records

#### List Views
- **Books List**: Tabular display with title, author name, year, publisher name
- **Authors List**: Card-based layout showing name, birth date, contact info
- **Publishers List**: Card-based layout showing name, address, website
- **Design Decision**: Different layouts for different entity types
- **Rationale**: Optimizes information display based on data characteristics

## Data Models

### Database Schema Design

```sql
-- Authors table
CREATE TABLE authors (
    id VARCHAR(36) PRIMARY KEY,  -- UUID
    name VARCHAR(100) NOT NULL,
    date_of_birth DATE,
    email VARCHAR(120),
    website VARCHAR(200),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL
);

-- Publishers table
CREATE TABLE publishers (
    id VARCHAR(36) PRIMARY KEY,  -- UUID
    name VARCHAR(100) NOT NULL,
    address TEXT,
    website VARCHAR(200),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL
);

-- Books table
CREATE TABLE books (
    id VARCHAR(36) PRIMARY KEY,  -- UUID
    title VARCHAR(200) NOT NULL,
    publication_year INTEGER NOT NULL,
    isbn VARCHAR(20),
    publisher_id VARCHAR(36) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL,
    FOREIGN KEY (publisher_id) REFERENCES publishers (id)
);

-- Book-Author junction table for many-to-many relationship
CREATE TABLE book_authors (
    book_id VARCHAR(36) NOT NULL,
    author_id VARCHAR(36) NOT NULL,
    PRIMARY KEY (book_id, author_id),
    FOREIGN KEY (book_id) REFERENCES books (id),
    FOREIGN KEY (author_id) REFERENCES authors (id)
);
```

### Data Validation Rules
- **Book Title**: Required, 1-200 characters, no special validation
- **Publication Year**: Required, integer, reasonable range (1000-current year + 1)
- **Book ISBN**: Optional, valid ISBN-10 or ISBN-13 format when provided
- **Author Name**: Required, 1-100 characters, alphabetic characters and spaces
- **Author Email**: Optional, valid email format when provided
- **Author Website**: Optional, valid URL format when provided
- **Publisher Name**: Required, 1-100 characters
- **Publisher Website**: Optional, valid URL format when provided

### Relationship Constraints
- **Design Decision**: Enforce referential integrity at database level
- **Rationale**: Prevents orphaned books without valid authors or publishers
- **Implementation**: Foreign key constraints with appropriate error handling

## Error Handling

### Validation Error Handling
- **Form Validation**: Client-side basic validation, server-side comprehensive validation
- **Error Display**: Flash messages for user feedback, inline form errors for field-specific issues
- **Design Decision**: Graceful degradation with informative error messages
- **Rationale**: Improves user experience and prevents data corruption

### Database Error Handling
- **Connection Errors**: Graceful handling with user-friendly error pages
- **Constraint Violations**: Specific error messages for foreign key violations
- **Data Integrity**: Transaction rollback on errors to maintain consistency

### Application Error Handling
- **404 Errors**: Custom page for missing resources
- **500 Errors**: Generic error page without exposing system details
- **Form Submission Errors**: Preserve user input and display specific error messages

## Testing Strategy

### Unit Testing Approach
- **Model Testing**: Validate model creation, relationships, and constraints
- **Form Testing**: Test validation rules and error handling
- **Route Testing**: Verify correct responses and redirects
- **Design Decision**: Focus on core functionality rather than comprehensive edge case coverage
- **Rationale**: Ensures reliability while maintaining development velocity

### Integration Testing
- **Database Operations**: Test CRUD operations across all models
- **Form Submission Flows**: End-to-end testing of create/edit/delete workflows
- **Relationship Testing**: Verify foreign key constraints and cascade behaviors

### Manual Testing Scenarios
- **User Workflow Testing**: Complete user journeys for each major feature
- **Browser Compatibility**: Basic testing across modern browsers
- **Responsive Design**: Ensure usability on different screen sizes

## Implementation Considerations

### Security Measures
- **CSRF Protection**: Flask-WTF provides built-in CSRF token handling
- **Input Sanitization**: SQLAlchemy ORM prevents SQL injection attacks
- **Form Validation**: Server-side validation prevents malicious input

### Performance Considerations
- **Database Indexing**: Primary keys and foreign keys automatically indexed
- **Query Optimization**: Use SQLAlchemy relationships for efficient joins
- **Pagination**: Implement for large collections (future enhancement)

### Scalability Design
- **Database Abstraction**: SQLAlchemy allows easy database engine switching
- **Modular Structure**: Separate models, forms, and routes for maintainability
- **Configuration Management**: Environment-based configuration for different deployments