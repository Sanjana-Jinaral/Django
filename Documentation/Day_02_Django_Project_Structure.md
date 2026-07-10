# Day 02 - Django Project Structure & manage.py

> **Course:** Django Bootcamp
> **Day:** 02
> **Topic:** Django Project Structure & `manage.py`

---

# 🎯 Learning Objectives

- Understand what a Django Project is.
- Learn the purpose of every file created by Django.
- Understand `manage.py`.
- Learn the role of `settings.py`.
- Learn the purpose of `urls.py`.
- Understand `__init__.py`, `wsgi.py`, and `asgi.py`.
- Answer interview questions confidently.

---

# 📂 Django Project Structure

```
myproject/
│
├── manage.py
│
└── myproject/
    ├── __init__.py
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

---

# 📘 What is a Django Project?

A **Django Project** is the complete web application that contains one or more Django apps.

### Example

Amazon Website

Project
   ↓
- User App
- Product App
- Payment App
- Order App

---

# 📘 manage.py

## Definition

`manage.py` is a command-line utility that helps developers interact with a Django project.
(Think of it as the remote control for your project. Instead of clicking buttons, you type commands. All are executed using manage.py)

## Uses

- Run the development server(**python manage.py runserver**)
- Create apps (**python manage.py startapp blog**)
- Apply migrations (**python manage.py migrate**)
- Create superuser/Admin (**python manage.py createsuperuser**)
- Execute management commands (**python manage.py runserver**)

## Common Commands

Run Server

```bash
python manage.py runserver
```

Create App

```bash
python manage.py startapp students
```

Create Migration

```bash
python manage.py makemigrations
```

Apply Migration

```bash
python manage.py migrate
```

Create Superuser

```bash
python manage.py createsuperuser
```

---

# 📘 settings.py

## Definition

`settings.py` is the main configuration file of a Django project. (Brain of the project)

## Stores/Examples

- Installed Apps
- Database Configuration
- Middleware
- Templates
- Static Files
- Language
- Time Zone
- Security Settings

Without this file Django won't know
- which database to use
- which apps are installed
- where templates are stored

---

# 📘 urls.py

## Definition

`urls.py` maps URLs to views.

Example

```
If user visits this URL   →  Call this View
/           → Home View
/about      → About View
/contact    → Contact View
```

Think of it as the **GPS** of your Django application.

---

# 📘 __init__.py

## Definition

`__init__.py` tells Python that the folder is a Python package.

Usually, beginners do not modify this file.

---

# 📘 wsgi.py

Used for deploying Django applications using **WSGI-compatible servers**.

Used mainly in production(WSGI Server), Development(runserver) environments.

---

# 📘 asgi.py

Used for asynchronous applications.

Examples

- Chat Applications
- Live Notifications
- WebSockets

---

# 📋 Quick Revision Table

| File | Purpose |
|------|---------|
| manage.py | Execute Django commands |
| settings.py | Project configuration |
| urls.py | URL routing |
| __init__.py | Makes the folder a Python package |
| wsgi.py | WSGI deployment entry point |
| asgi.py | ASGI deployment entry point |

---

# ⚡ Quick Revision

- Django Project = Complete web application
- manage.py = Command-line utility
- settings.py = Configuration file
- urls.py = URL routing
- __init__.py = Python package
- WSGI = Synchronous deployment
- ASGI = Asynchronous deployment

---

# 🐞 Debugging Notes

## What happens if settings.py is deleted?

The project will **not run** because Django cannot load:

- Installed apps
- Database configuration
- Templates
- Middleware
- Language
- Time zone
- Security settings

Without these configurations, Django cannot initialize the project.

---

## What happens if manage.py is renamed?

This command will fail:

```bash
python manage.py runserver
```

because the file no longer exists.

If renamed to `abc.py`, then use:

```bash
python abc.py runserver
```

Although this works, **renaming `manage.py` is not recommended** because it breaks the standard Django project convention.

---

# 🎤 Interview Questions & Answers

## 1. What is a Django Project?

**Answer:**

A Django Project is the complete web application that contains one or more Django apps along with project-level configurations.

---

## 2. What is manage.py?

**Answer:**

`manage.py` is a command-line utility that helps developers perform administrative tasks such as running the server, creating apps, applying migrations, and creating superusers.

---

## 3. Why do we use manage.py?

**Answer:**

We use `manage.py` to execute Django management commands and interact with the project.

---

## 4. What is settings.py?

**Answer:**

`settings.py` is the main configuration file of a Django project. It stores database settings, installed apps, middleware, templates, static files, language, time zone, and security settings.

---

## 5. What is urls.py?

**Answer:**

`urls.py` maps incoming URLs to their corresponding views.

---

## 6. What is __init__.py?

**Answer:**

It tells Python that the directory should be treated as a Python package.

---

## 7. What is WSGI?

**Answer:**

WSGI (Web Server Gateway Interface) is the standard interface used to deploy synchronous Python web applications.

---

## 8. What is ASGI?

**Answer:**

ASGI (Asynchronous Server Gateway Interface) supports asynchronous applications like WebSockets, chat applications, and live notifications.

---

## 9. Which file stores installed apps?

**Answer:**

`settings.py`

---

## 10. Which file stores database configuration?

**Answer:**

`settings.py`

---

## 11. Which file maps URLs?

**Answer:**

`urls.py`

---

## 12. Which command starts the development server?

**Answer:**

```bash
python manage.py runserver
```

---

## 13. Which command creates a Django app?

**Answer:**

```bash
python manage.py startapp app_name
```

Example:

```bash
python manage.py startapp students
```

---

# 💻 Practical Tasks

- Run the Django development server.
- Stop the server.
- Create an app named `students`.
- Observe the new files created.
- Explore `settings.py` and `urls.py`.

---

# 📝 Homework

1. Explain the purpose of each project file in your own words.
2. Create a Django app named `students`.
3. Write down three commands you learned today.
4. Revise the interview questions without looking at the answers.

---

# ⭐ Day 02 Summary

- Learned the Django project structure.
- Understood the purpose of every project file.
- Learned how to use `manage.py`.
- Explored `settings.py` and `urls.py`.
- Practiced Django commands.
- Solved debugging scenarios.
- Prepared for interview questions.

---

## ✅ Day 02 Status

**Completed ✔️**