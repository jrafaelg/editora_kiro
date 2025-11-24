# Setup Notes

## SQLAlchemy Installation Issue

During the initial setup, we encountered a compatibility issue between SQLAlchemy 2.x and Python 3.13. The error was:

```
AssertionError: Class <class 'sqlalchemy.sql.elements.SQLCoreOperations'> directly inherits TypingOnly but has additional attributes
```

## Resolution for Next Task

For task 2 (implementing data models), we will need to:

1. Install a compatible version of SQLAlchemy 2.x that works with Python 3.13
2. Add Flask-SQLAlchemy back to requirements.txt
3. Update the application factory to initialize the database extension

## Current Status

- ✅ Flask application structure created
- ✅ Virtual environment set up at `.venv`
- ✅ Basic dependencies installed (Flask, Flask-WTF, WTForms, python-dotenv)
- ✅ Application factory pattern implemented
- ✅ Basic routing structure created
- ✅ Configuration management with environment variables
- ⏳ SQLAlchemy integration pending for next task

## Directory Structure Created

```
app/
├── __init__.py              # Application factory
├── models/                  # Ready for SQLAlchemy models
├── routes/                  # Route blueprints
│   ├── __init__.py
│   ├── book_routes.py       # Basic home route implemented
│   ├── author_routes.py     # Placeholder
│   └── publisher_routes.py  # Placeholder
├── forms/                   # Ready for WTForms
├── templates/               # Ready for Jinja2 templates
└── static/css/              # Ready for CSS styles
```