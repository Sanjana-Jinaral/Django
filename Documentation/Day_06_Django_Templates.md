# Day 06 - Django Templates

> **Course:** Django Bootcamp
> **Day:** 06
> **Topic:** Django Templates, render() & Context

---

# 🎯 Learning Objectives

* Understand what Templates are.
* Learn why Templates are used.
* Configure the templates folder.
* Learn the `render()` function.
* Pass data from Views to Templates.
* Display data using Template Variables.
* Understand the Request → Template → Response cycle.

---

# 📘 What is a Template?

## Definition (Interview)

A **Template** is an HTML file used to display the user interface (UI) of a Django application.

## Simple Definition

A Template is an HTML page that Django sends to the browser.

Instead of writing HTML inside Python using `HttpResponse`, we create separate HTML files and let Django render them.

---

# 📘 Why Do We Use Templates?

Templates help separate **Business Logic** from the **Presentation Layer**.

### Benefits

* Clean code
* Easy to maintain
* Reusable HTML
* Better teamwork (Backend & Frontend developers can work independently)

---

# 📘 Template Folder Structure

Recommended structure:

```text
students/
│
├── templates/
│   └── students/
│       └── home.html
│
├── views.py
├── models.py
└── urls.py
```

Creating a folder with the app name inside `templates` avoids conflicts when multiple apps have files with the same name.

---

# 📘 Template Configuration

In `settings.py`:

```python
TEMPLATES = [
    {
        ...
        'DIRS': [],
        'APP_DIRS': True,
        ...
    }
]
```

### APP_DIRS

When `APP_DIRS = True`, Django automatically searches for the `templates` folder inside installed apps.

---

# 📘 render() Function

## Definition

The `render()` function loads an HTML template, combines it with data (Context), and returns an HTTP response.

## Syntax

```python
render(request, template_name, context=None)
```

---

# 📘 Example

## views.py

```python
from django.shortcuts import render

def home(request):
    return render(request, "students/home.html")
```

## home.html

```html
<!DOCTYPE html>
<html>
<head>
    <title>Home</title>
</head>
<body>

<h1>Welcome to Django Bootcamp 🚀</h1>

</body>
</html>
```

---

# 📘 Context

## Definition

A **Context** is a Python dictionary used to pass data from a View to a Template.

Example:

```python
{
    "name": "Sanjana",
    "age": 22
}
```

---

# 📘 Passing Data to a Template

## views.py

```python
from django.shortcuts import render

def home(request):
    return render(
        request,
        "students/home.html",
        {
            "name": "Sanjana",
            "age": 22
        }
    )
```

---

## home.html

```html
<h1>Hello {{ name }}</h1>

<p>Age: {{ age }}</p>
```

Output

```text
Hello Sanjana

Age: 22
```

---

# 📘 Template Variables

Template Variables display values passed through Context.

Syntax:

```django
{{ variable_name }}
```

Examples

```django
{{ name }}

{{ age }}

{{ city }}
```

---

# 📘 Template Tags

Template Tags perform logic inside HTML templates.

Syntax:

```django
{% tag %}
```

Examples

```django
{% if user %}
    Welcome
{% endif %}
```

```django
{% for student in students %}
    {{ student }}
{% endfor %}
```

---

# 📘 Request → Template → Response Cycle

```text
Browser
   │
   ▼
Request
   │
   ▼
urls.py
   │
   ▼
View
   │
   ▼
render()
   │
   ▼
Template (HTML)
   │
   ▼
HTTP Response
   │
   ▼
Browser
```

---

# 📋 Quick Revision

* Template = HTML page
* render() = Renders HTML and returns a response
* Context = Dictionary used to send data
* Template Variables = Display values using `{{ }}`
* Template Tags = Add logic using `{% %}`

---

# 🐞 Debugging Notes

## 1. Template Does Not Exist

### Problem

```python
return render(request, "home.html")
```

But the file does not exist.

### Error

```text
TemplateDoesNotExist
```

### Solution

Create the template or use the correct path.

---

## 2. Wrong Template Path

### File Location

```text
students/templates/students/home.html
```

### Wrong

```python
return render(request, "home.html")
```

### Correct

```python
return render(request, "students/home.html")
```

---

## 3. Forgot to Import render

```python
from django.shortcuts import render
```

### Error

```text
NameError: name 'render' is not defined
```

---

## 4. Variable Not Passed in Context

### HTML

```django
{{ name }}
```

### View

```python
return render(request, "students/home.html")
```

### Result

The variable will not display because it was not included in the Context dictionary.

---

# 🎤 Interview Questions & Answers

## 1. What is a Template?

**Answer:** A Template is an HTML file that defines the user interface of a Django application.

---

## 2. Why do we use Templates?

**Answer:** Templates separate business logic from the presentation layer, making applications easier to maintain and develop.

---

## 3. What is `render()`?

**Answer:** `render()` loads a template, combines it with Context data, and returns an HTTP response.

---

## 4. What is Context?

**Answer:** Context is a Python dictionary used to pass data from a View to a Template.

---

## 5. What are Template Variables?

**Answer:** Template Variables display values from the Context using `{{ variable_name }}`.

---

## 6. What are Template Tags?

**Answer:** Template Tags allow logic such as loops and conditions inside HTML using `{% %}`.

---

## 7. What is the difference between `HttpResponse` and `render()`?

| HttpResponse                              | render()                    |
| ----------------------------------------- | --------------------------- |
| Sends plain text or manually written HTML | Renders an HTML template    |
| No template required                      | Uses a template             |
| Suitable for simple responses             | Suitable for real web pages |

---

## 8. Which module contains `render()`?

**Answer:**

```python
from django.shortcuts import render
```

---

## 9. What happens if Django cannot find the template?

**Answer:** Django raises a **TemplateDoesNotExist** error.

---

## 10. Why is `APP_DIRS=True` important?

**Answer:** It tells Django to automatically search for templates inside installed apps.

---

## 11. How is data passed from a View to a Template?

**Answer:** By using the Context dictionary in the `render()` function.

---

## 12. Explain the Request → Template → Response cycle.

**Answer:**

1. Browser sends a request.
2. `urls.py` matches the URL.
3. The View processes the request.
4. `render()` loads the template.
5. Context data is inserted into the template.
6. HTML is returned as an HTTP response.
7. The browser displays the page.

---

# 💻 Practical Tasks

* Create `home.html`.
* Create `about.html`.
* Render both templates.
* Pass `name`, `age`, and `city` from the View.
* Display the values using Template Variables.

---

# 📝 Homework

1. Explain Templates in your own words.
2. Create two HTML pages.
3. Pass at least three variables from the View.
4. Practice all interview questions without looking at the answers.

---

# ⭐ Quick Cheat Sheet

| Topic                | Remember                          |
| -------------------- | --------------------------------- |
| Template             | HTML page                         |
| render()             | Loads template & returns response |
| Context              | Dictionary used to pass data      |
| `{{ }}`              | Template Variable                 |
| `{% %}`              | Template Tag                      |
| APP_DIRS             | Searches templates automatically  |
| TemplateDoesNotExist | Template not found error          |

---

# 🚀 Day 06 Summary

* Learned Django Templates.
* Understood the `render()` function.
* Passed data using Context.
* Displayed values using Template Variables.
* Introduced Template Tags.
* Learned debugging scenarios.
* Prepared interview questions.

---

## ✅ Day 06 Status

**Completed ✔️**
