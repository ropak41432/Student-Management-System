# Student Management System

A Django CRUD application for managing student records (`name`, `email`, `age`, `department`) with SQLite and Bootstrap 5.

## Features

- **Create:** Add a new student through an HTML form with field validation.
- **Read:** View all saved students in an HTML table.
- **Update:** Edit existing student details and save changes to SQLite.
- **Delete:** Confirm and remove a student record from the database.

## Project Structure

- `student_management/` — Django project configuration (`settings.py`, `urls.py`)
- `students/` — App containing the `Student` model, `StudentForm`, CRUD views, URLs, templates, and tests
- `static/css/style.css` — Custom styles loaded alongside Bootstrap 5

## Setup and Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Tests

```bash
python manage.py test
```
