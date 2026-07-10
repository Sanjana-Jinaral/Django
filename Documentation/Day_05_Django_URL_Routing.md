# Day 05 - Django URL Routing

> **Course:** Django Bootcamp
> **Day:** 05
> **Topic:** URL Routing, Dynamic URLs & Path Converters

---

# 🎯 Learning Objectives

* Understand URL Routing.
* Learn the `path()` function.
* Understand Static and Dynamic URLs.
* Learn Path Converters.
* Pass URL parameters to Views.
* Learn URL Naming.
* Prepare for Django interview questions.

---

# 📘 What is URL Routing?

## Definition (Interview)

**URL Routing** is the process of matching a requested URL to the appropriate View function.

## Simple Definition

When a user enters a URL in the browser, Django checks `urls.py` to determine which View should handle the request.

---

# 📘 What is `path()`?

## Syntax

```python
path(route, view, kwargs=None, name=None)
```

## Example

```python
path("about/", views.about)
```

### Explanation

* **route** → URL pattern
* **view** → Function that handles the request
* **kwargs** → Optional extra arguments
* **name** → Name given to the URL

---

# 📘 Static URL

A **Static URL** always remains the same.

Example

```python
path("", views.home)
path("about/", views.about)
path("contact/", views.contact)
```

Examples:

```
/
/about/
/contact/
```

---

# 📘 Dynamic URL

A **Dynamic URL** changes based on the value passed in the URL.

Example

```python
path("student/<int:id>/", views.student)
```

Browser

```
/student/101/
```

The value **101** is passed to the View.

---

# 📘 Path Converters

Django provides built-in converters to capture values from the URL.

| Converter | Description                                       |
| --------- | ------------------------------------------------- |
| `str`     | Accepts a string (default)                        |
| `int`     | Accepts an integer                                |
| `slug`    | Accepts letters, numbers, hyphens and underscores |
| `uuid`    | Accepts UUID values                               |
| `path`    | Accepts an entire path including `/`              |

---

# 📘 Integer Parameter Example

## urls.py

```python
path("student/<int:id>/", views.student)
```

## views.py

```python
from django.http import HttpResponse

def student(request, id):
    return HttpResponse(f"Student ID: {id}")
```

Browser

```
/student/10/
```

Output

```
Student ID: 10
```

---

# 📘 String Parameter Example

## urls.py

```python
path("hello/<str:name>/", views.hello)
```

## views.py

```python
from django.http import HttpResponse

def hello(request, name):
    return HttpResponse(f"Hello {name}")
```

Browser

```
/hello/Sanjana/
```

Output

```
Hello Sanjana
```

---

# 📘 Multiple Parameters

## urls.py

```python
path("profile/<str:name>/<int:age>/", views.profile)
```

## views.py

```python
from django.http import HttpResponse

def profile(request, name, age):
    return HttpResponse(f"Name: {name}, Age: {age}")
```

Browser

```
/profile/Sanjana/22/
```

Output

```
Name: Sanjana, Age: 22
```

---

# 📘 URL Naming

Assign a name to a URL for easier reference.Instead of remembering URLs everywhere, We give them names.

Example

```python
path("about/", views.about, name="about")
```

### Advantages

* Avoids hardcoding URLs
* Easy to maintain
* Makes projects more readable
* Useful with templates and redirects

---

# 📋 Quick Revision

* URL Routing = Connects URL to View
* `path()` = Defines URL patterns
* Static URL = Fixed URL
* Dynamic URL = URL with variables
* Path Converters = Capture values from URL
* URL Naming = Assigns a unique name to a URL

---

# 🐞 Debugging Notes

## 1. URL Parameter Missing in View

### urls.py

```python
path("student/<int:id>/", views.student)
```

### views.py

```python
def student(request):
    return HttpResponse("Hello")
```

### Result

Django raises a **TypeError** because the View expects fewer arguments than Django passes.

### Solution

```python
def student(request, id):
```

---

## 2. Wrong Data Type

Browser

```
/student/abc/
```

URL Pattern

```python
path("student/<int:id>/", views.student)
```

### Result

**404 Page Not Found**

### Reason

`abc` is not an integer, so the URL pattern does not match.

---

## 3. Forgot to Import Views

```python
from . import views
```

### Result

Django raises a **NameError** because `views` is not defined.

---

# 🎤 Interview Questions & Answers

## 1. What is URL Routing?

**Answer:** URL Routing is the process of mapping a requested URL to the appropriate View function.

---

## 2. What is the purpose of `path()`?

**Answer:** The `path()` function is used to define URL patterns and connect them to Views.

---

## 3. What is the difference between Static and Dynamic URLs?

**Answer:**

* Static URL → Fixed URL that never changes.
* Dynamic URL → URL that accepts values such as IDs or names.

---

## 4. What are Path Converters?

**Answer:** Path Converters capture values from a URL and pass them to the View.

---

## 5. Name the built-in Path Converters.

**Answer:**

* `str`
* `int`
* `slug`
* `uuid`
* `path`

---

## 6. What is URL Naming?

**Answer:** URL Naming assigns a unique name to a URL so it can be referenced without hardcoding the actual path.

---

## 7. Which file contains URL patterns?

**Answer:** `urls.py`

---

## 8. Which function defines URL patterns?

**Answer:** `path()`

---

## 9. What happens if a string is passed to an `<int:id>` converter?

**Answer:** Django does not match the URL pattern and returns a **404 Page Not Found** error.

---

## 10. Why should we use URL Naming?

**Answer:** It improves maintainability. If a URL changes, only the URL configuration needs updating instead of changing every hardcoded URL in the project.

---

## 11. What is the difference between `str` and `path` converters?

**Answer:**

* `str` matches a single URL segment.
* `path` matches an entire remaining path, including `/`.

---

## 12. What happens if the View parameters don't match the URL parameters?

**Answer:** Django raises a **TypeError** because the View receives incorrect arguments.

---

# 💻 Practical Tasks

* Create a Home page.
* Create an About page.
* Create a Contact page.
* Create `/hello/<str:name>/`
* Create `/student/<int:id>/`
* Create `/profile/<str:name>/<int:age>/`
* Test every URL in the browser.

---

# 📝 Homework

1. Explain URL Routing in your own words.
2. Practice all Path Converters.
3. Create three Dynamic URLs.
4. Revise the interview questions without looking at the answers.

---

# ⭐ Quick Cheat Sheet

| Topic       | Remember               |
| ----------- | ---------------------- |
| URL Routing | Connects URL to View   |
| `path()`    | Creates URL patterns   |
| Static URL  | Fixed URL              |
| Dynamic URL | URL with variables     |
| `int`       | Integer                |
| `str`       | String                 |
| `slug`      | SEO-friendly text      |
| `uuid`      | Unique identifier      |
| `path`      | Complete path          |
| URL Naming  | Avoids hardcoding URLs |

---

# 🚀 Day 05 Summary

* Learned URL Routing.
* Understood the `path()` function.
* Created Static URLs.
* Created Dynamic URLs.
* Used Path Converters.
* Passed parameters to Views.
* Learned URL Naming.
* Practiced debugging scenarios.
* Prepared for interview questions.

---

## ✅ Day 05 Status

**Completed ✔️**
