# Sticky Notes Application (Django)

A simple Django web application that allows users to create, view, update, and delete digital sticky notes.  
This project was built as part of the HyperionDev Software Engineering Bootcamp to practice Django models, views, templates, and CRUD functionality.

---

## Features

- Create new sticky notes  
- View all notes on the homepage  
- Edit/update existing notes  
- Delete notes  
- Notes stored in a SQLite database  
- Clean, simple UI using Django templates  
- Django admin panel enabled for managing notes  

---

## Project Structure

sticky_notes_application/
│
├── notes/                 # Django app containing models, views, templates
├── sticky_notes/          # Project settings and configuration
├── staticfiles/           # Static files
├── manage.py              # Django management ├── README.md
└── requirements.txt

---

## Installation & Setup

### 1. Create and activate a virtual environment

python -m venv env
source env/bin/activate   # Mac/Linux
env\Scripts\activate      # Windows


### 2. Install dependencies

pip install -r requirements.txt


### 3. Apply migrations

python manage.py migrate


### 4. Run the development server

python manage.py runserver

Then open your browser and visit:
http://127.0.0.1:8000/

---

## Django Admin (Optional)

To use the admin panel:
python manage.py createsuperuser

Then log in at:
http://127.0.0.1:8000/admin/

---

## Requirements

All dependencies are listed in `requirements.txt`.

---

## Notes

This project was completed as part of the HyperionDev Software Engineering Bootcamp to demonstrate understanding of Django fundamentals, CRUD operations, and template rendering.
