# Book Organizer

A Flask web application for organizing and managing a personal book collection.

## Project Structure

```
book-organizer/
├── app/
│   ├── __init__.py          # Application factory
│   ├── models/              # Data models (SQLAlchemy)
│   ├── routes/              # Route handlers
│   │   ├── __init__.py
│   │   ├── book_routes.py
│   │   ├── author_routes.py
│   │   └── publisher_routes.py
│   ├── forms/               # WTForms form classes
│   ├── templates/           # Jinja2 HTML templates
│   └── static/              # CSS, JS, images
│       └── css/
├── .venv/                   # Virtual environment
├── requirements.txt         # Python dependencies
├── run.py                   # Application entry point
├── .env                     # Environment variables
└── README.md
```

## Setup Instructions

1. **Virtual Environment**: Already created at `.venv`
2. **Dependencies**: Installed via `requirements.txt`
3. **Configuration**: Environment variables in `.env`

## Running the Application

```bash
# Activate virtual environment
.venv\Scripts\Activate.ps1  # Windows PowerShell
# or
.venv\Scripts\activate.bat  # Windows CMD

# Run the application
python run.py
```

The application will be available at `http://127.0.0.1:5000`

## Dependencies

- Flask 3.0.0 - Web framework
- Flask-WTF 1.2.1 - Form handling and CSRF protection
- WTForms 3.1.1 - Form validation
- python-dotenv 1.0.0 - Environment variable management

## Development Notes

- SQLAlchemy will be added in the next task for database functionality
- The application uses the factory pattern for better testability
- CSRF protection is enabled for all forms
- Environment-based configuration for different deployment scenarios