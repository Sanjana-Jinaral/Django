# Day 17 — Django CRUD Application

## 🎯 Learning Objectives

By the end of Day 17, you should understand and be able to build a complete Django CRUD application.

CRUD means:

* **C** → Create
* **R** → Read
* **U** → Update
* **D** → Delete

Today we connect the concepts learned in previous days:

```text
Models
   ↓
ORM
   ↓
ModelForms
   ↓
Views
   ↓
URLs
   ↓
Templates
   ↓
Database
```

---

# 1. What is CRUD?

CRUD represents the four basic operations performed on data.

| Operation | Meaning              | Django Example                 |
| --------- | -------------------- | ------------------------------ |
| Create    | Add new data         | `form.save()`                  |
| Read      | Retrieve data        | `Student.objects.all()`        |
| Update    | Modify existing data | `form.save()` with `instance=` |
| Delete    | Remove data          | `student.delete()`             |

### Real-world example

A student management system:

```text
CREATE → Add Student
READ   → View Students
UPDATE → Edit Student
DELETE → Delete Student
```

CRUD is one of the most important patterns in web application development.

---

# 2. Project We Are Building

We will build a:

## Student Management System

Each student contains:

```text
id
name
email
age
course
```

Example:

```text
1 | Rahul | rahul@gmail.com | 21 | Python
2 | Priya | priya@gmail.com | 22 | Django
3 | Arjun | arjun@gmail.com | 20 | Java
```

---

# 3. Application Architecture

The basic Django CRUD flow is:

```text
Browser
   ↓
URL
   ↓
View
   ↓
ModelForm / ORM
   ↓
Model
   ↓
Database
   ↓
View
   ↓
Template
   ↓
Browser
```

For example, when creating a student:

```text
User submits form
        ↓
POST request
        ↓
Django View
        ↓
ModelForm
        ↓
Validation
        ↓
form.save()
        ↓
Database
        ↓
redirect()
        ↓
Student List
```

---

# 4. Project Structure

A basic structure can look like:

```text
student_tracker/
│
├── manage.py
│
├── student_tracker/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
└── students/
    ├── migrations/
    ├── templates/
    │   └── students/
    │       ├── student_list.html
    │       ├── student_form.html
    │       └── student_confirm_delete.html
    │
    ├── admin.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    └── views.py
```

---

# 5. Step 1 — Create the Model

File:

```text
students/models.py
```

```python
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.name
```

### Explanation

```python
name = models.CharField(max_length=100)
```

Stores text.

```python
email = models.EmailField()
```

Stores email addresses and provides Django's email validation.

```python
age = models.IntegerField()
```

Stores integer values.

```python
course = models.CharField(max_length=100)
```

Stores the student's course.

---

# 6. Create Database Tables

Run:

```bash
python manage.py makemigrations
```

Then:

```bash
python manage.py migrate
```

Remember:

```text
models.py
    ↓
makemigrations
    ↓
Migration file
    ↓
migrate
    ↓
Database table
```

---

# 7. Step 2 — Create a ModelForm

File:

```text
students/forms.py
```

```python
from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ["name", "email", "age", "course"]
```

A ModelForm automatically creates form fields from the model.

Instead of manually writing:

```python
name = forms.CharField(...)
email = forms.EmailField(...)
age = forms.IntegerField(...)
course = forms.CharField(...)
```

we use:

```python
class StudentForm(forms.ModelForm):
```

---

# 8. Why ModelForm?

A regular Django form:

```python
class StudentForm(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    age = forms.IntegerField()
```

requires us to define fields manually.

A ModelForm:

```python
class StudentForm(forms.ModelForm):
```

gets fields from the model.

Therefore:

```text
Model
  ↓
ModelForm
  ↓
HTML Form
```

This reduces duplicate code.

---

# 9. CREATE Operation

File:

```text
students/views.py
```

```python
from django.shortcuts import render, redirect
from .forms import StudentForm


def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect("student_list")

    else:
        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {"form": form}
    )
```

---

## How CREATE works

### Step 1

User opens:

```text
/students/add/
```

This is a GET request.

Django creates:

```python
form = StudentForm()
```

An empty form is displayed.

---

### Step 2

User submits:

```text
Name: Rahul
Email: rahul@gmail.com
Age: 21
Course: Django
```

The browser sends:

```python
request.POST
```

---

### Step 3

Django creates the form:

```python
form = StudentForm(request.POST)
```

---

### Step 4

Validate:

```python
if form.is_valid():
```

---

### Step 5

Save:

```python
form.save()
```

The record is inserted into the database.

---

### Step 6

Redirect:

```python
return redirect("student_list")
```

The user is sent to the student list.

---

# 10. READ Operation

Add:

```python
from .models import Student
```

Then:

```python
def student_list(request):

    students = Student.objects.all()

    return render(
        request,
        "students/student_list.html",
        {"students": students}
    )
```

The important ORM query is:

```python
Student.objects.all()
```

It retrieves all Student objects.

---

# 11. READ Flow

```text
Browser
   ↓
/students/
   ↓
student_list()
   ↓
Student.objects.all()
   ↓
Database
   ↓
QuerySet
   ↓
Context
   ↓
Template
   ↓
Browser
```

---

# 12. UPDATE Operation

Updating an existing record requires:

```python
instance=student
```

Example:

```python
def edit_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()

            return redirect("student_list")

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "students/student_form.html",
        {"form": form}
    )
```

---

# 13. Why is `instance=` Important?

Consider:

```python
form = StudentForm(request.POST)
```

Django treats this as a new object.

```text
New Form
   ↓
New Model Object
   ↓
INSERT
```

But:

```python
form = StudentForm(
    request.POST,
    instance=student
)
```

tells Django:

> Update this existing student.

Therefore:

```text
Existing Object
       ↓
ModelForm(instance=student)
       ↓
save()
       ↓
UPDATE
```

---

# 14. CREATE vs UPDATE

### CREATE

```python
form = StudentForm(request.POST)

if form.is_valid():
    form.save()
```

Result:

```text
New database record
```

### UPDATE

```python
form = StudentForm(
    request.POST,
    instance=student
)

if form.is_valid():
    form.save()
```

Result:

```text
Existing database record updated
```

### Important interview point

> `instance=` allows a ModelForm to update an existing model object instead of creating a new one.

---

# 15. DELETE Operation

```python
def delete_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":

        student.delete()

        return redirect("student_list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student}
    )
```

The important line:

```python
student.delete()
```

removes the database record.

---

# 16. Why Use POST for Delete?

We should not perform destructive actions simply because someone visits a GET URL.

For example, avoid designing deletion as:

```text
GET /students/delete/5/
```

where the GET itself deletes the record.

Instead:

```text
GET
 ↓
Show confirmation page

POST
 ↓
Delete record
```

This is a safer and more appropriate design.

---

# 17. Complete `views.py`

```python
from django.shortcuts import render, redirect

from .models import Student
from .forms import StudentForm


def student_list(request):

    students = Student.objects.all()

    return render(
        request,
        "students/student_list.html",
        {"students": students}
    )


def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect("student_list")

    else:
        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {"form": form}
    )


def edit_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()

            return redirect("student_list")

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "students/student_form.html",
        {"form": form}
    )


def delete_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":

        student.delete()

        return redirect("student_list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"student": student}
    )
```

---

# 18. Step 3 — Application URLs

Create:

```text
students/urls.py
```

```python
from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.student_list,
        name="student_list"
    ),

    path(
        "add/",
        views.add_student,
        name="add_student"
    ),

    path(
        "edit/<int:id>/",
        views.edit_student,
        name="edit_student"
    ),

    path(
        "delete/<int:id>/",
        views.delete_student,
        name="delete_student"
    ),
]
```

---

# 19. Project URLs

File:

```text
student_tracker/urls.py
```

```python
from django.contrib import admin
from django.urls import path, include


urlpatterns = [

    path("admin/", admin.site.urls),

    path(
        "students/",
        include("students.urls")
    ),
]
```

Now:

```text
/students/
```

connects to:

```text
students/urls.py
```

---

# 20. Understanding Dynamic URLs

This URL:

```python
path(
    "edit/<int:id>/",
    views.edit_student,
    name="edit_student"
)
```

matches:

```text
/students/edit/1/
/students/edit/2/
/students/edit/10/
```

For:

```text
/students/edit/5/
```

Django passes:

```python
id = 5
```

to:

```python
edit_student(request, id=5)
```

Then:

```python
student = Student.objects.get(id=5)
```

retrieves that student.

---

# 21. Student List Template

File:

```text
templates/students/student_list.html
```

```html
<!DOCTYPE html>
<html>

<head>
    <title>Students</title>
</head>

<body>

    <h1>Student Management</h1>

    <a href="{% url 'add_student' %}">
        Add Student
    </a>

    <hr>

    {% for student in students %}

        <h3>{{ student.name }}</h3>

        <p>Email: {{ student.email }}</p>

        <p>Age: {{ student.age }}</p>

        <p>Course: {{ student.course }}</p>

        <a href="{% url 'edit_student' student.id %}">
            Edit
        </a>

        <a href="{% url 'delete_student' student.id %}">
            Delete
        </a>

        <hr>

    {% empty %}

        <p>No students found.</p>

    {% endfor %}

</body>

</html>
```

---

# 22. Student Form Template

File:

```text
templates/students/student_form.html
```

```html
<!DOCTYPE html>
<html>

<head>
    <title>Student Form</title>
</head>

<body>

    <h1>Student Form</h1>

    <form method="POST">

        {% csrf_token %}

        {{ form.as_p }}

        <button type="submit">
            Save
        </button>

    </form>

    <a href="{% url 'student_list' %}">
        Back
    </a>

</body>

</html>
```

Important:

```django
{% csrf_token %}
```

must be included in POST forms protected by Django's CSRF mechanism.

---

# 23. Delete Confirmation Template

File:

```text
templates/students/student_confirm_delete.html
```

```html
<!DOCTYPE html>
<html>

<head>
    <title>Delete Student</title>
</head>

<body>

    <h1>Delete Student</h1>

    <p>
        Are you sure you want to delete
        {{ student.name }}?
    </p>

    <form method="POST">

        {% csrf_token %}

        <button type="submit">
            Yes, Delete
        </button>

    </form>

    <a href="{% url 'student_list' %}">
        Cancel
    </a>

</body>

</html>
```

---

# 24. Complete CRUD Flow

## CREATE

```text
Browser
   ↓
/students/add/
   ↓
add_student()
   ↓
StudentForm
   ↓
is_valid()
   ↓
form.save()
   ↓
Database INSERT
   ↓
redirect()
   ↓
student_list
```

---

## READ

```text
Browser
   ↓
/students/
   ↓
student_list()
   ↓
Student.objects.all()
   ↓
Database
   ↓
QuerySet
   ↓
Template
   ↓
Browser
```

---

## UPDATE

```text
Browser
   ↓
/students/edit/5/
   ↓
edit_student()
   ↓
Student.objects.get(id=5)
   ↓
StudentForm(instance=student)
   ↓
is_valid()
   ↓
form.save()
   ↓
Database UPDATE
```

---

## DELETE

```text
Browser
   ↓
/students/delete/5/
   ↓
delete_student()
   ↓
Confirmation page
   ↓
POST
   ↓
student.delete()
   ↓
Database DELETE
```

---

# 25. Post/Redirect/Get (PRG)

After a successful POST, we commonly redirect:

```python
form.save()

return redirect("student_list")
```

instead of directly rendering the next page.

The pattern is:

```text
POST
 ↓
Process data
 ↓
Redirect
 ↓
GET
 ↓
Display page
```

This is called:

> **Post/Redirect/Get (PRG)**

One benefit is reducing accidental duplicate submissions when the user refreshes the resulting page.

---

# 26. CRUD + ORM

CRUD operations map closely to ORM operations.

### CREATE

```python
Student.objects.create(
    name="Rahul",
    email="rahul@gmail.com",
    age=21,
    course="Django"
)
```

or:

```python
form.save()
```

### READ

```python
Student.objects.all()
```

```python
Student.objects.get(id=1)
```

```python
Student.objects.filter(course="Django")
```

### UPDATE

```python
student = Student.objects.get(id=1)

student.name = "Rahul Sharma"

student.save()
```

or:

```python
form.save()
```

with:

```python
instance=student
```

### DELETE

```python
student = Student.objects.get(id=1)

student.delete()
```

---

# 27. Important Error — `DoesNotExist`

This can cause an error:

```python
student = Student.objects.get(id=id)
```

If the student doesn't exist, Django raises:

```text
Student.DoesNotExist
```

A common approach is:

```python
from django.shortcuts import get_object_or_404
```

Then:

```python
student = get_object_or_404(Student, id=id)
```

If the student doesn't exist, Django returns a 404 response instead of exposing an unhandled exception.

Example:

```python
from django.shortcuts import render, redirect, get_object_or_404


def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    ...
```

This is a useful real-world improvement.

---

# 28. CRUD Interview Questions

## Q1. What is CRUD?

CRUD stands for:

```text
Create
Read
Update
Delete
```

These are the basic operations performed on persistent data.

---

## Q2. What is the difference between Create and Update in ModelForm?

Create:

```python
form = StudentForm(request.POST)
```

Update:

```python
form = StudentForm(
    request.POST,
    instance=student
)
```

`instance=` tells Django which existing object should be updated.

---

## Q3. Why do we use `instance=`?

To bind the ModelForm to an existing model object.

Without `instance`:

```text
New object
```

With `instance`:

```text
Existing object → update
```

---

## Q4. What does `Student.objects.all()` return?

It returns a Django QuerySet containing all Student objects matching the query.

---

## Q5. What does `student.delete()` do?

It deletes the corresponding database record represented by that model instance.

---

## Q6. Why shouldn't DELETE normally happen through GET?

GET should generally be safe and not cause destructive state changes.

A DELETE operation should normally be triggered through an appropriate state-changing request such as POST or DELETE, depending on the application/API design.

---

## Q7. Why use `redirect()` after a successful POST?

It implements the Post/Redirect/Get pattern and helps prevent duplicate submissions caused by refreshing the POST result page.

---

## Q8. What is `request.POST`?

It contains submitted form data from a POST request.

---

## Q9. Why use `form.is_valid()`?

It validates the submitted data and performs the form's cleaning and validation logic.

If validation succeeds:

```python
form.cleaned_data
```

contains the cleaned values.

---

## Q10. What is the difference between `forms.Form` and `forms.ModelForm`?

### `forms.Form`

A general-purpose form where fields are explicitly defined.

### `forms.ModelForm`

A form connected to a Django model whose fields can be generated from that model.

---

## Q11. What is `get_object_or_404()`?

It attempts to retrieve an object and returns an HTTP 404 response if the object doesn't exist.

Example:

```python
student = get_object_or_404(Student, id=id)
```

---

## Q12. What is Post/Redirect/Get?

A web design pattern:

```text
POST
 ↓
Process
 ↓
Redirect
 ↓
GET
```

It prevents the browser's refresh from directly repeating the original POST request.

---

# 29. Debugging Challenges

## Challenge 1

You write:

```python
form = StudentForm(request.POST)

if form.is_valid():
    form.save()
```

inside an edit view.

You wanted to update student #5, but a new student is created.

### Question

What is missing?

**Answer:**

```python
instance=student
```

Correct:

```python
form = StudentForm(
    request.POST,
    instance=student
)
```

---

# Challenge 2

You get:

```text
NoReverseMatch
```

for:

```django
{% url 'edit_student' student.id %}
```

Check:

1. Does the URL have the correct name?

```python
name="edit_student"
```

2. Does the URL require an ID?

```python
edit/<int:id>/
```

3. Did you pass the ID?

```django
{% url 'edit_student' student.id %}
```

4. Did you include the application URLs?

```python
path("students/", include("students.urls"))
```

---

# Challenge 3

Delete isn't working.

Your form contains:

```html
<form method="GET">
```

For the confirmation form, change it to:

```html
<form method="POST">
```

and include:

```django
{% csrf_token %}
```

---

# Challenge 4 — Logic

Suppose:

```text
ID    Name
1     Rahul
2     Priya
3     Arjun
```

The user edits:

```text
ID = 2
Name = Priya Sharma
```

Flow:

```text
Browser
   ↓
/students/edit/2/
   ↓
edit_student(request, id=2)
   ↓
Student.objects.get(id=2)
   ↓
StudentForm(instance=student)
   ↓
User submits new data
   ↓
POST
   ↓
StudentForm(request.POST, instance=student)
   ↓
is_valid()
   ↓
form.save()
   ↓
Database UPDATE
```

The important point is that `instance=student` tells Django that the existing student should be updated.

---

# 30. Day 17 Practical Assignment

Build the complete:

## Student Management CRUD

### Requirements

### Model

Create:

```text
name
email
age
course
```

### CREATE

Add a student.

### READ

Display all students.

### UPDATE

Edit an existing student.

### DELETE

Delete a student after confirmation.

### Validation

Add:

```text
age >= 18
```

using ModelForm validation.

### Navigation

Your application should have:

```text
Student List
     ↓
Add Student

Student List
     ↓
Edit

Student List
     ↓
Delete
```

---

# 31. Day 17 Checklist

Before moving to Day 18, you should be able to explain:

* [ ] What CRUD means
* [ ] How to create a ModelForm
* [ ] How to create data using a ModelForm
* [ ] How to retrieve data using ORM
* [ ] How to update using `instance=`
* [ ] How to delete a model instance
* [ ] How dynamic URLs work
* [ ] How `<int:id>` works
* [ ] Why CSRF is used
* [ ] Why DELETE should not normally happen through GET
* [ ] What `redirect()` does
* [ ] What PRG means
* [ ] What `get_object_or_404()` does
* [ ] How Models, Forms, Views, URLs and Templates connect

---

# 🧠 Day 17 Cheat Sheet

```text
CREATE
form = StudentForm(request.POST)

if form.is_valid():
    form.save()
```

```text
READ
Student.objects.all()
```

```text
GET ONE
Student.objects.get(id=1)
```

```text
UPDATE
StudentForm(
    request.POST,
    instance=student
)
```

```text
DELETE
student.delete()
```

```text
SAFE GET
get_object_or_404(Student, id=id)
```

```text
REDIRECT
return redirect("student_list")
```

---

# 🚀 What Day 17 Means for Your Software Engineer Roadmap

You are still in:

```text
TIER 1 — MUST KNOW
```

Current progress:

```text
Python                  ✅
Django Fundamentals    ✅
Models                  ✅
ORM                     ✅
ModelForms              ✅
CRUD                    🔥 Day 17
MySQL                   ⏭️
DRF                     ⏭️
Authentication          ⏭️
CRUD APIs               ⏭️
Git/GitHub              🟡
```

The next major stage is:

```text
Django
   ↓
MySQL
   ↓
Django REST Framework
   ↓
REST APIs
   ↓
Authentication
   ↓
JWT
   ↓
React
   ↓
Full Stack Project
```

**Don't just read Day 17—build the CRUD application yourself. That's where the real learning starts.**
