# Faizan Iftikhar Portfolio

A modern, responsive, single-page scrolling portfolio website built with Django, HTML, CSS, and Vanilla JavaScript.

## Features
- **Responsive Design**: Looks great on desktop, tablet, and mobile devices.
- **Modern UI**: Warm color palette, glassmorphism elements, and smooth scrolling.
- **Dynamic Content**: Data is driven by a SQLite database via Django.
- **Contact Form**: Fully functional contact form that saves messages to the database.
- **Admin Panel**: Easy management of profile info, skills, projects, services, and contact messages.

## Technologies Used
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Python, Django
- **Database**: SQLite3

## Folder Structure
```text
FaizanPortfolio/
├── FaizanPortfolio/    # Django project configuration
├── website/            # Django app handling views and models
├── static/             # Static files (CSS, JS, Images)
├── templates/          # HTML templates
├── media/              # User-uploaded files (e.g., profile picture)
├── db.sqlite3          # SQLite Database
└── manage.py           # Django management script
```

## Installation Guide

### Prerequisites
- Python 3.8 or higher installed on your system.

### Python Environment Setup
1. Open a terminal in the project directory.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - On Windows:
     ```bash
     .\venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

### Installing Django
Install Django within your virtual environment:
```bash
pip install django
```

### Running Migrations
To set up the database, run the following commands:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Running the Development Server
Start the Django development server:
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser to view the website.
Visit `http://127.0.0.1:8000/admin/` to access the admin panel.

### Static & Media Configuration
- Static files (CSS, JS) are served from the `static/` directory.
- Media files (uploaded images like the profile photo) are served from the `media/` directory during development.
