# Day 13 - Passing Data from Views to Templates (Context)

> **Course:** Django Bootcamp
> **Day:** 13
> **Topic:** Context, Views, Templates & Displaying Database Data

---

# 🎯 Learning Objectives

* Understand Context.
* Learn how Views communicate with Templates.
* Display database records in HTML.
* Learn `render()`.
* Learn `{% for %}` with QuerySets.
* Learn `forloop.counter`.
* Handle empty QuerySets.
* Prepare for interview questions.

---

# 📘 What is Context?

## Definition (Interview)

A **Context** is a Python dictionary used to pass data from a Django View to a Template.

## Simple Definition

Context acts as a **container** that carries data from the View to the HTML page.

Example:

```python
context = {
    "name": "Sanjana",
    "age": 22
}
```

---

# 📘 Why Do We Need Context?

Templates cannot directly access the database.

The View retrieves the data and sends it through a **Context Dictionary**.

Flow:

```text
Database
    │
    ▼
View
    │
    ▼
Context
    │
    ▼
Template
```

---

# 📘 Fetch Data from Database

```python
from .models import Student

students = Student.objects.all()
```

`students` is a **QuerySet** containing all student records.

---

# 📘 Passing Data to a Template

```python
from django.shortcuts import render
from .models import Student

def student_list(request):
    students = Student.objects.all()

    context = {
        "students": students
    }

    return render(request, "students/student_list.html", context)
```

---

# 📘 Understanding `render()`

Syntax:

```python
render(request, template_name, context)
```

| Parameter       | Purpose                    |
| --------------- | -------------------------- |
| `request`       | Current HTTP request       |
| `template_name` | HTML template              |
| `context`       | Dictionary containing data |

---

# 📘 Display Data in HTML

```django
<h1>Student List</h1>

<ul>
{% for student in students %}
    <li>{{ student.name }} - {{ student.age }}</li>
{% endfor %}
</ul>
```

Output:

```text
Student List

Sanjana - 22

Rahul - 21

Priya - 20
```

---

# 📘 The `{% for %}` Loop

Used to iterate through QuerySets or lists.

Example:

```django
{% for student in students %}
    {{ student.name }}
{% endfor %}
```

Each iteration represents one database object.

---

# 📘 Access Model Fields

```django
{{ student.name }}

{{ student.age }}
```

Use **dot notation** to access model fields.

---

# 📘 `forloop.counter`

Displays the current loop number.

Example:

```django
{% for student in students %}
    {{ forloop.counter }}.
    {{ student.name }}
{% endfor %}
```

Output:

```text
1. Sanjana
2. Rahul
3. Priya
```

---

# 📘 Handle Empty Data

```django
{% if students %}

    {% for student in students %}
        {{ student.name }}
    {% endfor %}

{% else %}

    No students found.

{% endif %}
```

Always provide a message when no data exists.

---

# 📘 Complete Flow

```text
Browser
   │
   ▼
URL
   │
   ▼
View
   │
   ▼
Student.objects.all()
   │
   ▼
QuerySet
   │
   ▼
Context
   │
   ▼
render()
   │
   ▼
Template
   │
   ▼
Browser
```

---

# 📘 Example Project

### `views.py`

```python
from django.shortcuts import render
from .models import Student

def student_list(request):
    students = Student.objects.all()

    return render(
        request,
        "students/student_list.html",
        {"students": students}
    )
```

---

### `urls.py`

```python
from django.urls import path
from .views import student_list

urlpatterns = [
    path("students/", student_list, name="student_list"),
]
```

---

### `student_list.html`

```django
<h1>Student List</h1>

{% if students %}

<ul>

{% for student in students %}

<li>

{{ forloop.counter }}.
{{ student.name }}
({{ student.age }})

</li>

{% endfor %}

</ul>

{% else %}

<p>No students available.</p>

{% endif %}
```

---

# 📋 Quick Revision

* Context = Dictionary passed from View to Template.
* `render()` connects View and Template.
* `objects.all()` returns a QuerySet.
* `{% for %}` loops through QuerySets.
* `forloop.counter` displays serial numbers.
* Use `{% if %}` to handle empty QuerySets.

---

# 🐞 Debugging Notes

## 1. Typo in Manager Name

Incorrect:

```python
Student.object.all()
```

Correct:

```python
Student.objects.all()
```

### Result

Raises:

```text
AttributeError
```

because the manager name is `objects`, not `object`.

---

## 2. Forgot Context

```python
return render(request, "student_list.html")
```

Template:

```django
{{ students }}
```

### Result

The template receives no `students` variable.

The page will not display the student data.

---

## 3. Wrong Field Name

Template:

```django
{{ student.salary }}
```

Model:

```python
name
age
```

### Result

Nothing is displayed because the field does not exist.

---

## 4. Wrong Template Path

```python
return render(request, "student.html", context)
```

If the template file does not exist at that location:

### Result

```text
TemplateDoesNotExist
```

---

## 5. Forgot `{% endfor %}`

```django
{% for student in students %}
```

Without:

```django
{% endfor %}
```

### Result

Django raises a template syntax error.

---

# 🎤 Interview Questions & Answers

## 1. What is Context?

**Answer:** Context is a Python dictionary used to pass data from a View to a Template.

---

## 2. Why do we use Context?

**Answer:** It allows the View to send dynamic data to the HTML template.

---

## 3. What does `render()` do?

**Answer:** It combines a request, a template, and a context dictionary to generate an HTTP response.

---

## 4. What is a QuerySet?

**Answer:** A QuerySet is a collection of model objects returned by the Django ORM.

---

## 5. How do you pass data from a View to a Template?

**Answer:**

```python
context = {
    "students": students
}

return render(request, "student_list.html", context)
```

---

## 6. What does `{% for %}` do?

**Answer:** It loops through a QuerySet or list and displays each item.

---

## 7. What is `forloop.counter`?

**Answer:** It returns the current iteration number starting from 1.

---

## 8. Why do we use `{% if %}` before displaying data?

**Answer:** It checks whether data exists before trying to display it.

---

## 9. Can Templates directly access the database?

**Answer:** No. Templates only display data passed by the View through the Context.

---

## 10. Explain the flow from the database to the browser.

**Answer:**

```text
Database
   ↓
Model (ORM)
   ↓
View
   ↓
Context
   ↓
Template
   ↓
Browser
```

---

# 💻 Practical Tasks

1. Create five student records.
2. Fetch all students using `objects.all()`.
3. Pass the QuerySet using Context.
4. Display students in HTML.
5. Show numbering with `forloop.counter`.
6. Display **"No students found"** when the database is empty.

---

# 📝 Homework

### Theory

1. Define Context.
2. Explain `render()`.
3. Explain the flow from View to Template.
4. Explain the purpose of `forloop.counter`.

### Practical

* Display all students.
* Display all books.
* Use `{% if %}` and `{% for %}`.
* Show serial numbers using `forloop.counter`.

---

# ⭐ Quick Cheat Sheet

| Topic             | Remember                      |
| ----------------- | ----------------------------- |
| Context           | Dictionary passed to Template |
| QuerySet          | Collection of model objects   |
| `objects.all()`   | Retrieve all records          |
| `render()`        | Connect View and Template     |
| `{% for %}`       | Loop through data             |
| `{{ }}`           | Display variable              |
| `forloop.counter` | Loop numbering                |
| `{% if %}`        | Check if data exists          |
| Wrong Manager     | `objects`, not `object`       |
| Missing Context   | Template receives no data     |

---

# 🚀 Day 13 Summary

* Learned Context.
* Passed QuerySets to Templates.
* Displayed database records in HTML.
* Used `{% for %}` and `forloop.counter`.
* Handled empty QuerySets.
* Practiced debugging scenarios.
* Prepared interview questions.

---

## ✅ Day 13 Status

**Completed ✔️**
