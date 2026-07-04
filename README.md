# Job Application Tracker - Odoo Module

A custom Odoo 17 module to track job applications throughout the hiring process.

## Features

- Track job applications with company, position, and location
- Visual status bar: Applied → Interview → Technical Test → Offer → Rejected
- Kanban view grouped by application status
- Automatic calculation of days since application date
- Validation constraints to prevent duplicate applications and future dates

## Technical Highlights

- Custom Odoo ORM model with multiple field types
- Computed field using `@api.depends` decorator
- Python constraint using `@api.constrains` and `ValidationError`
- SQL constraint at the PostgreSQL level
- Multiple views: List, Form, Kanban

## Installation

1. Copy the `job_tracker` folder to your Odoo addons directory
2. Restart Odoo server
3. Enable Developer Mode
4. Go to Apps → Update Apps List
5. Search for "Job Tracker" and install

## Module Structure

- `job_tracker/`
  - `__manifest__.py`
  - `__init__.py`
  - `models/`
    - `__init__.py`
    - `job_application.py`
  - `views/`
    - `job_application_views.xml`
  - `security/`
    - `ir.model.access.csv`
  - `README.md`

## Author

Hasan Alsaafen - [GitHub](https://github.com/HasanAlsaafen)
