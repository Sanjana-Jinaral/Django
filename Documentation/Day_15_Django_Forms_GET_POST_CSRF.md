# Day 15 - Django Forms, GET, POST & CSRF

> **Course:** Django Software Engineer Roadmap
> **Day:** 15
> **Topic:** Forms, GET, POST, CSRF & Form Validation

---

# 🎯 Learning Objectives

By the end of Day 15, you should understand:

* HTML Forms
* GET and POST
* `request.GET`
* `request.POST`
* CSRF protection
* `{% csrf_token %}`
* Django Forms
* Form validation
* `is_valid()`
* `cleaned_data`
* HTML Forms vs Django Forms

---

# 1. What is a Form?

A **form** allows users to send information to a web application.

Examples:

* Login
* Registration
* Search
* Contact form
* Student registration
* Profile update
* Checkout

Example:

```html
<form method="POST">

    <input type="text" name="name">

    <button type="submit">
        Submit
    </button>

</form>
```

---

# 2. GET Method

## Definition

**GET** is an HTTP method primarily used to retrieve data from a server.

Example URL:

```text
/students/?name=Sanjana
```

Django:

```python
request.GET
```

Example:

```python
name = request.GET.get("name")
```

### Characteristics

* Data is commonly sent through the URL.
* Can be bookmarked.
* Useful for searching and filtering.
* Should not be used for sensitive information.

---

# 3. POST Method

## Definition

**POST** is an HTTP method generally used to submit data to the server, especially when the request changes server-side state.

Example:

```html
<form method="POST">
```

Django:

```python
request.POST
```

Example:

```python
name = request.POST.get("name")
```

### Characteristics

* Data is sent in the request body.
* Commonly used for creating or updating data.
* Not displayed as URL query parameters.
* Django POST forms normally require CSRF protection.

---

# 4. GET vs POST

| GET                          | POST                         |
| ---------------------------- | ---------------------------- |
| Mainly retrieves data        | Submits/changes data         |
| Data commonly appears in URL | Data is sent in request body |
| Can be bookmarked            | Usually not bookmarkable     |
| Useful for search/filtering  | Useful for forms             |
| `request.GET`                | `request.POST`               |

### Interview Answer

> GET is primarily used to retrieve data, while POST is generally used to submit data to the server, especially when the request causes a state change.

---

# 5. `request.GET`

Suppose the URL is:

```text
/students/?name=Sanjana
```

View:

```python
def search_student(request):

    name = request.GET.get("name")

    print(name)

    return render(request, "search.html")
```

Output:

```text
Sanjana
```

---

# 6. `request.POST`

HTML:

```html
<form method="POST">

    <input type="text" name="name">

    <button type="submit">
        Submit
    </button>

</form>
```

View:

```python
def student_create(request):

    if request.method == "POST":

        name = request.POST.get("name")

        print(name)

    return render(request, "student_form.html")
```

---

# 7. `request.method`

A view can receive different HTTP methods.

Example:

```python
def student_create(request):

    if request.method == "POST":

        name = request.POST.get("name")

    return render(request, "student_form.html")
```

This allows us to execute code only when the request is a POST request.

---

# 8. What is CSRF?

## Definition

**CSRF (Cross-Site Request Forgery)** is an attack where an attacker tricks an authenticated user's browser into sending an unwanted request to a website where the user is already authenticated.

Django provides built-in CSRF protection.

---

# 9. `{% csrf_token %}`

For a Django POST form:

```django
<form method="POST">

    {% csrf_token %}

    <input type="text" name="name">

    <button type="submit">
        Submit
    </button>

</form>
```

Django generates a hidden CSRF token.

The token helps Django verify that the request originated from a legitimate form.

---

# 10. Missing CSRF Token

If CSRF protection is required but the correct token is missing, Django may reject the request with:

```text
403 Forbidden
CSRF verification failed.
```

This is a security feature.

---

# 11. Simple Student Form

## `views.py`

```python
from django.shortcuts import render
from .models import Student

def add_student(request):

    if request.method == "POST":

        name = request.POST.get("name")
        age = request.POST.get("age")

        Student.objects.create(
            name=name,
            age=age
        )

    return render(request, "students/add_student.html")
```

---

## `add_student.html`

```django
<h1>Add Student</h1>

<form method="POST">

    {% csrf_token %}

    <label>Name:</label>

    <input type="text" name="name">

    <br><br>

    <label>Age:</label>

    <input type="number" name="age">

    <br><br>

    <button type="submit">
        Add Student
    </button>

</form>
```

### Flow

```text
User
  ↓
HTML Form
  ↓
POST Request
  ↓
Django View
  ↓
request.POST
  ↓
Student.objects.create()
  ↓
Database
```

---

# 12. What is a Django Form?

Django provides a **Forms framework** that helps developers create and validate forms.

It provides:

* Form fields
* Validation
* Error messages
* Data cleaning
* HTML form rendering

---

# 13. Creating a Django Form

Create:

```text
students/forms.py
```

```python
from django import forms

class StudentForm(forms.Form):

    name = forms.CharField(max_length=100)

    age = forms.IntegerField()
```

---

# 14. Using the Form in a View

```python
from django.shortcuts import render
from .forms import StudentForm

def add_student(request):

    form = StudentForm()

    return render(
        request,
        "students/add_student.html",
        {"form": form}
    )
```

---

# 15. Displaying a Django Form

```django
<h1>Add Student</h1>

<form method="POST">

    {% csrf_token %}

    {{ form.as_p }}

    <button type="submit">
        Submit
    </button>

</form>
```

`{{ form.as_p }}` renders the form fields using paragraph elements.

---

# 16. Processing a POST Request with Django Forms

```python
def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            name = form.cleaned_data["name"]
            age = form.cleaned_data["age"]

            print(name)
            print(age)

    else:

        form = StudentForm()

    return render(
        request,
        "students/add_student.html",
        {"form": form}
    )
```

---

# 17. `is_valid()`

```python
form.is_valid()
```

Validates the submitted form data.

It returns:

```text
True
```

if the form is valid.

Otherwise:

```text
False
```

Django stores validation errors in the form.

---

# 18. `cleaned_data`

After successful validation:

```python
form.is_valid()
```

validated data can be accessed using:

```python
form.cleaned_data
```

Example:

```python
if form.is_valid():

    name = form.cleaned_data["name"]
    age = form.cleaned_data["age"]
```

### Important

Access `cleaned_data` after the form has successfully been validated.

---

# 19. Request → Form → Validation

Remember this pattern:

```text
GET
 ↓
Empty Form
```

For submission:

```text
POST
 ↓
StudentForm(request.POST)
 ↓
is_valid()
 ↓
cleaned_data
 ↓
Process / Save
```

---

# 20. HTML Form vs Django Form

| HTML Form                      | Django Form                     |
| ------------------------------ | ------------------------------- |
| Fields manually created        | Fields can be defined in Python |
| Validation mostly manual       | Built-in server-side validation |
| Error handling manual          | Built-in error handling         |
| More low-level control         | Faster development              |
| No Django-specific abstraction | Integrated with Django          |

---

# 🐞 Debugging Notes

## 1. Missing CSRF Token

Incorrect:

```html
<form method="POST">
```

Correct:

```django
<form method="POST">

    {% csrf_token %}

</form>
```

---

## 2. Wrong Input Name

HTML:

```html
<input type="text" name="name">
```

Incorrect:

```python
name = request.POST.get("username")
```

Correct:

```python
name = request.POST.get("name")
```

The name in the HTML input must match the key you retrieve.

---

## 3. Accessing `cleaned_data` Before Validation

Incorrect:

```python
name = form.cleaned_data["name"]
```

Correct:

```python
if form.is_valid():

    name = form.cleaned_data["name"]
```

---

## 4. Forgetting `method="POST"`

If your view expects:

```python
if request.method == "POST":
```

the form should submit using:

```html
<form method="POST">
```

---

# 🎤 Interview Questions & Answers

## 1. What is a Django Form?

**Answer:**

A Django Form is a Python class provided by Django's Forms framework that helps create, render, validate, and process form data.

---

## 2. What is GET?

**Answer:**

GET is an HTTP method primarily used to retrieve data from a server. Query parameters are commonly sent through the URL.

---

## 3. What is POST?

**Answer:**

POST is an HTTP method generally used to submit data to a server, especially when the operation changes server-side state.

---

## 4. What is CSRF?

**Answer:**

CSRF is an attack where an attacker tricks a user's authenticated browser into making an unwanted request to a website.

---

## 5. What does `{% csrf_token %}` do?

**Answer:**

It inserts a CSRF token into a Django form so Django can verify the authenticity of the POST request.

---

## 6. What is `request.GET`?

**Answer:**

`request.GET` is a QueryDict containing query parameters submitted through the GET request.

---

## 7. What is `request.POST`?

**Answer:**

`request.POST` is a QueryDict containing form data submitted through a POST request.

---

## 8. What is `is_valid()`?

**Answer:**

`is_valid()` validates the submitted form data according to the form's validation rules and returns `True` or `False`.

---

## 9. What is `cleaned_data`?

**Answer:**

`cleaned_data` contains the validated and cleaned form data after `is_valid()` succeeds.

---

## 10. Difference between `request.POST` and `cleaned_data`?

**Answer:**

`request.POST` contains the submitted data before Django form validation, while `cleaned_data` contains data that has passed Django's form validation and cleaning process.

---

## 11. Why is CSRF protection important?

**Answer:**

It helps prevent attackers from making unauthorized state-changing requests using a victim's authenticated browser session.

---

## 12. What happens if the CSRF token is missing?

**Answer:**

Django can reject the request and return a `403 Forbidden` response with a CSRF verification failure.

---

# 🏆 Practical Task

Build a **Student Registration Form** containing:

```text
Name
Email
Age
Course
Submit
```

Requirements:

* Use a Django Form.
* Use POST.
* Include `{% csrf_token %}`.
* Validate the fields.
* Display validation errors.
* Access `cleaned_data`.
* Save the student to the database.
* Display a success message after successful registration.

---

# 🧠 Quick Revision Cheat Sheet

```text
GET
→ Retrieve data
→ request.GET
→ Data commonly in URL

POST
→ Submit/change data
→ request.POST
→ Data in request body

CSRF
→ Protects against Cross-Site Request Forgery

{% csrf_token %}
→ Adds CSRF protection to Django forms

Django Form
→ Form creation + validation + cleaning

is_valid()
→ Validates form

cleaned_data
→ Validated form data
```

---

# 🔥 Most Important Code Pattern

```python
def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            name = form.cleaned_data["name"]
            age = form.cleaned_data["age"]

            # Process / save data

    else:

        form = StudentForm()

    return render(
        request,
        "students/add_student.html",
        {"form": form}
    )
```

---

# 📌 Day 15 Key Takeaways

* Forms allow users to submit data.
* GET is mainly used for retrieving data.
* POST is commonly used for submitting/changing data.
* `request.GET` accesses GET parameters.
* `request.POST` accesses POST data.
* CSRF protects state-changing requests against CSRF attacks.
* `{% csrf_token %}` is normally included in Django POST forms.
* Django Forms provide validation and data cleaning.
* `is_valid()` performs validation.
* `cleaned_data` contains validated data.

---

## ✅ Day 15 Status

**Completed ✔️**

### ⭐ Interview Priority

**GET vs POST:** ⭐⭐⭐⭐⭐
**CSRF:** ⭐⭐⭐⭐⭐
**Django Forms:** ⭐⭐⭐⭐⭐
**`is_valid()` / `cleaned_data`:** ⭐⭐⭐⭐⭐
