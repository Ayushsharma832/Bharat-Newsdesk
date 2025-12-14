# India News Website

A full-stack news publishing website for India built with Python and Django.

## Overview

This is a role-based news website where:
- **Admin**: Can manage users and view all news via Django admin
- **Uploader (Journalist/Reporter)**: Can upload news articles with title, description, state, and district
- **Viewer**: Can only view published news articles

## Project Structure

```
newsproject/          # Django project settings
├── settings.py       # Project configuration
├── urls.py          # Main URL routing
├── wsgi.py          # WSGI application

accounts/            # Authentication app
├── models.py        # User groups signal
├── views.py         # Login, logout, register views
├── forms.py         # User registration form
├── urls.py          # Auth URL routes
├── admin.py         # Custom user admin

news/                # News app
├── models.py        # State, District, News models
├── views.py         # News list, detail, upload views
├── forms.py         # News upload form
├── urls.py          # News URL routes
├── admin.py         # News admin configuration
├── decorators.py    # Role-based access decorators
└── management/commands/seed_data.py  # Seed Indian states/districts

templates/           # HTML templates
├── base.html        # Base layout with Bootstrap
├── accounts/        # Login, register templates
└── news/            # News list, detail, upload templates

static/css/          # CSS styles
```

## User Roles

1. **Admin**: Full access via Django admin panel
2. **Uploader**: Can create news articles
3. **Viewer**: Read-only access to news

## Features

- User registration with role selection
- Django authentication with login/logout
- News filtering by State and District
- Dynamic district loading based on state selection
- Responsive Bootstrap 5 UI
- CSRF protection on all forms
- Role-based access control

## Running the Project

```bash
python manage.py runserver 0.0.0.0:5000
```

## Admin Access

Access Django admin at `/admin/` with a superuser account.

## Database

Using SQLite for development. The database includes:
- All Indian states and union territories
- Major districts for each state
