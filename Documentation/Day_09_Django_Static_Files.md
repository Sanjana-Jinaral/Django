# Day 09 - Django Static Files (CSS, JavaScript & Images)

> **Course:** Django Bootcamp
> **Day:** 09
> **Topic:** Static Files (`static/`, `STATIC_URL`, `{% load static %}`, CSS, JavaScript & Images)

---

# 🎯 Learning Objectives

* Understand Static Files.
* Learn why Static Files are used.
* Configure the `static/` folder.
* Learn `STATIC_URL`.
* Use `{% load static %}`.
* Link CSS, JavaScript, and Images.
* Prepare for interview questions.

---

# 📘 What are Static Files?

## Definition (Interview)

**Static Files** are files that do not change dynamically and are served directly to the browser. They include CSS, JavaScript, images, fonts, and icons.

## Simple Definition

Static Files are used to make a website beautiful and interactive.

Examples:

* CSS → Styling
* JavaScript → Interactivity
* Images → Visual content

---

# 📘 Why Do We Use Static Files?

Without Static Files:

* Plain HTML pages
* No colors
* No animations
* No images

With Static Files:

* Better design
* Interactive website
* Improved user experience

---

# 📘 Types of Static Files

| Type       | Example                   |
| ---------- | ------------------------- |
| CSS        | `style.css`               |
| JavaScript | `script.js`               |
| Images     | `logo.png`, `profile.jpg` |
| Fonts      | `.ttf`, `.woff`           |
| Icons      | `favicon.ico`             |

---

# 📘 Recommended Folder Structure

```text
website/
│
├── static/
│   └── website/
│       ├── css/
│       │   └── style.css
│       ├── js/
│       │   └── script.js
│       └── images/
│           └── logo.png
│
├── templates/
├── views.py
├── urls.py
└── models.py
```

### Why create the app name inside `static/`?

It prevents filename conflicts when multiple Django apps contain files with the same name.

Example:

```text
students/static/students/css/style.css
teachers/static/teachers/css/style.css
```

---

# 📘 `STATIC_URL`

In `settings.py`:

```python
STATIC_URL = "static/"
```

## Purpose

`STATIC_URL` defines the URL prefix used to access static files during development.

Example:

```text
/static/website/css/style.css
```

---

# 📘 `{% load static %}`

Before using any static file inside a template, load the static template tag.

```django
{% load static %}
```

### Why?

It enables Django's `{% static %}` template tag.

---

# 📘 Linking a CSS File

### `style.css`

```css
body {
    background-color: lightblue;
}

h1 {
    color: navy;
}
```

### `base.html`

```django
{% load static %}

<link rel="stylesheet" href="{% static 'website/css/style.css' %}">
```

---

# 📘 Linking JavaScript

### `script.js`

```javascript
console.log("Welcome to Django!");
```

### `base.html`

```django
{% load static %}

<script src="{% static 'website/js/script.js' %}"></script>
```

**Best Practice:** Place the `<script>` tag before the closing `</body>` tag.

---

# 📘 Displaying Images

Place the image inside:

```text
website/static/website/images/logo.png
```

Template:

```django
{% load static %}

<img src="{% static 'website/images/logo.png' %}" alt="Logo">
```

---

# 📘 Why Use `{% static %}`?

❌ Hardcoded Path

```html
<link rel="stylesheet" href="/static/style.css">
```

✅ Correct

```django
<link rel="stylesheet" href="{% static 'website/css/style.css' %}">
```

Using `{% static %}` makes the project portable and easier to maintain.

---

# 📘 Difference Between Templates and Static Files

| Templates               | Static Files                            |
| ----------------------- | --------------------------------------- |
| HTML + DTL              | CSS, JS, Images                         |
| Display dynamic content | Control design and client-side behavior |
| Stored in `templates/`  | Stored in `static/`                     |

---

# 📋 Quick Revision

* `static/` → Stores CSS, JS, Images.
* `STATIC_URL` → URL prefix for static files.
* `{% load static %}` → Enables the `static` template tag.
* `{% static %}` → Generates the correct path to static files.

---

# 🐞 Debugging Notes

## 1. Forgot `{% load static %}`

### Template

```django
<link rel="stylesheet" href="{% static 'website/css/style.css' %}">
```

### Error

```text
TemplateSyntaxError: Invalid block tag 'static'
```

### Solution

```django
{% load static %}
```

---

## 2. Wrong File Path

### File

```text
website/static/website/css/style.css
```

### Wrong

```django
{% static 'css/style.css' %}
```

### Correct

```django
{% static 'website/css/style.css' %}
```

---

## 3. Image Not Displaying

### File

```text
website/static/images/logo.png
```

### Template

```django
{% static 'website/images/logo.png' %}
```

### Result

Image not found because the folder structure does not match the path.

---

## 4. CSS Not Applying

Possible Reasons:

* Forgot `{% load static %}`
* Wrong file path
* CSS file not saved
* Browser cache (try hard refresh: **Ctrl + F5**)

---

## 5. JavaScript Not Running

Possible Reasons:

* Wrong file path
* Script file missing
* JavaScript errors in browser console

---

# 🎤 Interview Questions & Answers

## 1. What are Static Files?

**Answer:** Static Files are files like CSS, JavaScript, images, fonts, and icons that are served directly to the browser.

---

## 2. Why do we use Static Files?

**Answer:** To add styling, interactivity, and visual content to a website.

---

## 3. What is `STATIC_URL`?

**Answer:** It defines the URL prefix used to access static files during development.

---

## 4. Why do we use `{% load static %}`?

**Answer:** It loads Django's static template tag so static files can be referenced in templates.

---

## 5. How do you link a CSS file?

**Answer:**

```django
{% load static %}
<link rel="stylesheet" href="{% static 'website/css/style.css' %}">
```

---

## 6. How do you link a JavaScript file?

**Answer:**

```django
<script src="{% static 'website/js/script.js' %}"></script>
```

---

## 7. How do you display an image?

**Answer:**

```django
<img src="{% static 'website/images/logo.png' %}" alt="Logo">
```

---

## 8. Why should we use `{% static %}` instead of hardcoded paths?

**Answer:** It automatically generates the correct URL and makes the project portable and maintainable.

---

## 9. Why is the app name included inside the `static/` folder?

**Answer:** To avoid filename conflicts when multiple apps have files with the same name.

---

## 10. Difference between Templates and Static Files?

**Answer:**

* Templates contain HTML and Django Template Language.
* Static Files contain CSS, JavaScript, images, fonts, and icons.

---

## 11. What happens if `{% load static %}` is missing?

**Answer:** Django raises a `TemplateSyntaxError` because the `static` tag is not recognized.

---

## 12. Where should JavaScript be placed?

**Answer:** Usually before the closing `</body>` tag for better page loading performance.

---

# 💻 Practical Tasks

* Create `style.css`.
* Create `script.js`.
* Add a logo image.
* Link all static files in `base.html`.
* Verify CSS, JavaScript, and images are working.

---

# 📝 Homework

1. Explain Static Files in your own words.
2. Explain the difference between Templates and Static Files.
3. Create a portfolio page using CSS, JavaScript, and an image.
4. Practice all interview questions.

---

# ⭐ Quick Cheat Sheet

| Topic                       | Remember                    |
| --------------------------- | --------------------------- |
| Static Files                | CSS, JavaScript, Images     |
| `static/`                   | Stores static assets        |
| `STATIC_URL`                | URL prefix for static files |
| `{% load static %}`         | Loads static template tag   |
| `{% static %}`              | Generates static file path  |
| CSS                         | Styling                     |
| JavaScript                  | Interactivity               |
| Images                      | Visual content              |
| Missing `{% load static %}` | `TemplateSyntaxError`       |
| Wrong Path                  | Static file not found       |

---

# 🚀 Day 09 Summary

* Learned Static Files.
* Created the `static/` folder.
* Configured `STATIC_URL`.
* Used `{% load static %}`.
* Linked CSS, JavaScript, and Images.
* Practiced debugging scenarios.
* Prepared interview questions.

---

## ✅ Day 09 Status

**Completed ✔️**

