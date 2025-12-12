# Feedback Management System (Django)

A simple web app where users can register, login, and submit feedback.  
Admin can view all feedback from the admin panel and a custom feedback list page.

## Features

- User registration and login using Django auth
- Authenticated users can submit feedback
- Admin/staff can view all feedback
- SQLite database
- Bootstrap-based simple UI

## Tech Stack

- Python
- Django
- SQLite
- HTML, CSS (Bootstrap)

## Setup Instructions

```bash
git clone <this-repo-url>
cd django-feedback-system

python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
