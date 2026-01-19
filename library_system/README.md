# Library Management System

A comprehensive library management system built with Django that allows you to manage books, authors, and borrowing records.

## Features

- **Books Management**: Add, view, edit, and delete books with details like title, author, genre, and publication date.
- **Authors Management**: Manage authors with their contact information and biographies.
- **Borrowing System**: Track book borrowing and returns with due dates.
- **Search & Filter**: Search and filter functionality across all models.
- **Export to Excel**: Export all data to an Excel file with multiple sheets.
- **Responsive Design**: Works on desktop and mobile devices.
- **Admin Interface**: Built-in Django admin interface for advanced management.

## Tech Stack

- **Backend**: Django 4.2+
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Database**: SQLite (default, can be configured for other databases)
- **Dependencies**:
  - openpyxl: For Excel export functionality
  - python-dateutil: For date handling
  - pytz: For timezone support

## Prerequisites

- Python 3.8+
- pip (Python package manager)

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd library_system
   ```

2. **Create and activate a virtual environment**:
   ```bash
   # On Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (admin)**:
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create an admin account.

6. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the application**:
   - Main Application: http://127.0.0.1:8000/
   - Admin Interface: http://127.0.0.1:8000/admin/

## Usage

### Books
- **View Books**: Navigate to the home page to see a list of all books.
- **Add a Book**: Click "Add Book" and fill in the details.
- **Edit/Delete**: Use the action buttons next to each book.

### Authors
- **View Authors**: Click "Authors" in the navigation bar.
- **Add an Author**: Click "Add Author" and provide the required information.

### Borrowing
- **View Borrow Records**: Click "Borrow Records" in the navigation.
- **Borrow a Book**: Click "Borrow Book" and fill in the details.
- **Return a Book**: Edit the borrow record and set the return date.

### Export Data
- Click "Export to Excel" in the navigation bar to download all data as an Excel file.

## Project Structure

```
library_system/
├── library/                  # Main app
│   ├── migrations/           # Database migrations
│   ├── static/               # Static files (CSS, JS, images)
│   ├── templates/library/    # HTML templates
│   ├── admin.py             # Admin configuration
│   ├── apps.py              # App config
│   ├── forms.py             # Form definitions
│   ├── models.py            # Database models
│   ├── urls.py              # URL routing
│   └── views.py             # View functions/classes
├── library_system/          # Project settings
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py              # WSGI config
├── manage.py                # Django management script
└── requirements.txt         # Python dependencies
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a new Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
