# Day 16 — Django ModelForms & Form Validation

## 🎯 Learning Objectives

By the end of Day 16, you should understand:

* What is a ModelForm?
* Why use ModelForms?
* `forms.ModelForm`
* `Meta.model`
* `Meta.fields`
* `fields = "__all__"`
* `exclude`
* `form.save()`
* `form.save(commit=False)`
* ModelForm validation
* `clean_<field>()`
* `clean()`
* Create vs Update
* `instance=`
* Post/Redirect/Get (PRG)
* Practical ModelForm usage
* Interview questions
* Debugging common ModelForm problems

---

# 1. What is a ModelForm?

A **ModelForm** is a Django form that is directly connected to a model.

It allows us to create HTML forms based on our database model.

Instead of manually defining every form field, Django can generate the fields from the model.

### Example Model

```python
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    course = models.CharField(max_length=100)
```

Instead of manually creating:

```python
class StudentForm(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    age = forms.IntegerField()
    course = forms.CharField()
```

we can use:

```python
from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ["name", "email", "age", "course"]
```

Django creates the form fields from the model.

---

# 2. Why Use ModelForms?

ModelForms are useful because they:

* Reduce duplicate code
* Connect forms directly to models
* Provide automatic validation
* Make saving data easier
* Make CRUD applications easier to build
* Keep forms and models consistent

The basic relationship is:

```text
Model
  ↓
ModelForm
  ↓
HTML Form
  ↓
User Input
  ↓
Validation
  ↓
Database
```

---

# 3. Creating a ModelForm

Create:

```text
students/forms.py
```

Example:

```python
from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ["name", "email", "age", "course"]
```

---

# 4. Understanding `Meta`

Inside a ModelForm we normally use:

```python
class Meta:
```

The `Meta` class provides configuration for the ModelForm.

Two important options are:

```python
model = Student
fields = ["name", "email", "age", "course"]
```

---

# 5. `Meta.model`

```python
class Meta:
    model = Student
```

This tells Django:

> This form is connected to the Student model.

Therefore Django knows which model fields should be represented by the form.

---

# 6. `Meta.fields`

```python
class Meta:
    model = Student
    fields = ["name", "email", "age", "course"]
```

This tells Django exactly which model fields should appear in the form.

### Recommended approach

Explicitly listing fields is usually safer:

```python
fields = ["name", "email", "age", "course"]
```

It prevents accidentally exposing additional model fields later.

---

# 7. `fields = "__all__"`

You can also write:

```python
class Meta:
    model = Student
    fields = "__all__"
```

This includes all editable model fields in the form.

However, for real applications, explicitly selecting fields is often preferable when you want tighter control over what users can edit.

---

# 8. `exclude`

You can exclude specific fields:

```python
class Meta:
    model = Student
    exclude = ["created_at"]
```

This means:

> Generate the form using model fields except `created_at`.

---

# 9. Rendering a ModelForm

In the template:

```html
<form method="POST">

    {% csrf_token %}

    {{ form.as_p }}

    <button type="submit">
        Save
    </button>

</form>
```

Django automatically renders the form fields.

---

# 10. What Does `{{ form.as_p }}` Do?

```django
{{ form.as_p }}
```

renders the form fields wrapped in paragraph tags.

Conceptually:

```html
<p>
    <label>Name:</label>
    <input type="text">
</p>

<p>
    <label>Email:</label>
    <input type="email">
</p>
```

Django generates the HTML based on the ModelForm.

---

# 11. ModelForm Validation

ModelForms automatically perform validation based on the model fields.

For example:

```python
email = models.EmailField()
```

will perform email-related validation.

And:

```python
name = models.CharField(max_length=100)
```

will validate the field according to the model field configuration.

Validation is triggered with:

```python
form.is_valid()
```

Example:

```python
if form.is_valid():
    form.save()
```

---

# 12. `cleaned_data`

After successful validation:

```python
form.cleaned_data
```

contains the cleaned and validated values.

Example:

```python
if form.is_valid():

    name = form.cleaned_data["name"]
    email = form.cleaned_data["email"]
```

Remember:

```text
request.POST
     ↓
Raw submitted data
     ↓
ModelForm
     ↓
is_valid()
     ↓
cleaned_data
```

`request.POST` is the submitted data.

`cleaned_data` contains data after Django's form validation and cleaning.

---

# 13. Custom Field Validation

Sometimes built-in validation isn't enough.

Suppose:

> Students must be at least 18 years old.

We can create custom validation.

```python
from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ["name", "email", "age", "course"]

    def clean_age(self):

        age = self.cleaned_data["age"]

        if age < 18:
            raise forms.ValidationError(
                "Student must be at least 18 years old."
            )

        return age
```

---

# 14. How `clean_age()` Works

Django sees:

```python
def clean_age(self):
```

and understands that this method is custom validation for the `age` field.

Flow:

```text
User enters age
      ↓
Django validates age
      ↓
clean_age()
      ↓
Check age < 18
      ↓
Error OR return age
```

If:

```text
age = 16
```

Django raises:

```text
Student must be at least 18 years old.
```

If:

```text
age = 21
```

the method returns:

```python
return age
```

---

# 15. Why Return the Value?

At the end of field-level validation:

```python
return age
```

returns the cleaned value back to Django.

Correct:

```python
def clean_age(self):

    age = self.cleaned_data["age"]

    if age < 18:
        raise forms.ValidationError("Must be 18+")

    return age
```

---

# 16. `clean_<field>()`

The naming convention is:

```text
clean_<field_name>()
```

Examples:

```python
clean_age()
clean_email()
clean_name()
clean_course()
```

For example:

```python
def clean_email(self):

    email = self.cleaned_data["email"]

    if email.endswith("@example.com"):
        raise forms.ValidationError(
            "This email domain is not allowed."
        )

    return email
```

---

# 17. Form-Wide Validation with `clean()`

Sometimes validation depends on multiple fields.

Example:

```text
password
confirm_password
```

We need to compare both fields.

Use:

```python
def clean(self):
```

Example:

```python
class RegistrationForm(forms.Form):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:

            raise forms.ValidationError(
                "Passwords do not match."
            )

        return cleaned_data
```

---

# 18. `clean_<field>()` vs `clean()`

### `clean_<field>()`

Use when validating **one specific field**.

Example:

```python
def clean_age(self):
```

Use for:

```text
Age must be >= 18
```

### `clean()`

Use when validation depends on **multiple fields**.

Example:

```python
def clean(self):
```

Use for:

```text
password == confirm_password
```

---

# 19. ModelForm `save()`

The most important ModelForm method is:

```python
form.save()
```

Example:

```python
if form.is_valid():
    form.save()
```

This:

1. Creates or updates the model instance
2. Saves it to the database

For a new form:

```text
ModelForm
   ↓
save()
   ↓
INSERT
   ↓
Database
```

For an existing object:

```text
ModelForm(instance=student)
   ↓
save()
   ↓
UPDATE
   ↓
Database
```

---

# 20. `save(commit=False)`

Sometimes we want to create the model object without immediately saving it.

Use:

```python
form.save(commit=False)
```

Example:

```python
if form.is_valid():

    student = form.save(commit=False)

    student.created_by = request.user

    student.save()
```

The important difference:

```python
form.save()
```

saves immediately.

```python
form.save(commit=False)
```

creates the model instance but does not save it to the database yet.

---

# 21. Why Use `commit=False`?

Suppose our model contains:

```python
created_by
```

and we want to assign the current logged-in user.

We can do:

```python
student = form.save(commit=False)

student.created_by = request.user

student.save()
```

Flow:

```text
Form
 ↓
save(commit=False)
 ↓
Model instance in memory
 ↓
Modify additional fields
 ↓
save()
 ↓
Database
```

---

# 22. CREATE with ModelForm

Example:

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
        "students/add_student.html",
        {"form": form}
    )
```

---

# 23. POST Request Flow

When the user submits the form:

```text
HTML Form
    ↓
POST
    ↓
request.POST
    ↓
StudentForm(request.POST)
    ↓
is_valid()
    ↓
form.save()
    ↓
Database
```

---

# 24. Updating an Existing Object

Suppose we already have:

```python
student = Student.objects.get(id=1)
```

To update it:

```python
form = StudentForm(
    request.POST,
    instance=student
)
```

Then:

```python
if form.is_valid():
    form.save()
```

---

# 25. Complete Update Example

```python
from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student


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

        form = StudentForm(
            instance=student
        )

    return render(
        request,
        "students/student_form.html",
        {"form": form}
    )
```

---

# 26. Create vs Update

This is extremely important.

## Create

```python
form = StudentForm(request.POST)
```

Then:

```python
form.save()
```

Result:

```text
NEW database record
```

---

## Update

```python
form = StudentForm(
    request.POST,
    instance=student
)
```

Then:

```python
form.save()
```

Result:

```text
EXISTING database record updated
```

---

# 27. Why `instance=` Matters

Without:

```python
instance=student
```

Django doesn't know that you want to update a particular existing object.

With:

```python
instance=student
```

the form is bound to that object.

Remember:

> `instance=` is the key to updating an existing object with a ModelForm.

---

# 28. Post/Redirect/Get (PRG)

After successful form submission:

```python
form.save()

return redirect("student_list")
```

This follows the **Post/Redirect/Get** pattern.

Flow:

```text
POST
 ↓
Process form
 ↓
Save data
 ↓
Redirect
 ↓
GET
 ↓
Display page
```

This helps prevent accidental duplicate submissions when the resulting page is refreshed.

---

# 29. Complete ModelForm Example

```python
from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:

        model = Student

        fields = [
            "name",
            "email",
            "age",
            "course"
        ]

    def clean_age(self):

        age = self.cleaned_data["age"]

        if age < 18:

            raise forms.ValidationError(
                "Student must be at least 18 years old."
            )

        return age
```

---

# 30. ModelForm vs Form

| Feature                        | `forms.Form`     | `forms.ModelForm`    |
| ------------------------------ | ---------------- | -------------------- |
| Connected to model             | ❌                | ✅                    |
| Fields automatically generated | ❌                | ✅                    |
| Automatic model validation     | ❌                | ✅                    |
| Can save directly to DB        | ❌                | ✅                    |
| Useful for CRUD                | Possible         | Excellent            |
| Manual field definition        | Usually required | Usually not required |

---

# 31. Real-World Architecture

A ModelForm-based Django application often follows:

```text
User
 ↓
HTML Form
 ↓
POST Request
 ↓
View
 ↓
ModelForm
 ↓
Validation
 ↓
Model
 ↓
Database
 ↓
Redirect
 ↓
Template
```

---

# 32. Common Mistakes

## Mistake 1 — Forgetting `fields`

Wrong:

```python
class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
```

Correct:

```python
class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ["name", "email", "age", "course"]
```

---

## Mistake 2 — Forgetting `instance`

Wrong for updating:

```python
form = StudentForm(request.POST)
```

Correct:

```python
form = StudentForm(
    request.POST,
    instance=student
)
```

---

## Mistake 3 — Saving `commit=False` Without Final Save

Wrong:

```python
student = form.save(commit=False)

student.course = "Django"
```

The database is not updated yet.

Correct:

```python
student = form.save(commit=False)

student.course = "Django"

student.save()
```

---

## Mistake 4 — Not Returning the Cleaned Value

Wrong:

```python
def clean_age(self):

    age = self.cleaned_data["age"]

    if age < 18:
        raise forms.ValidationError("Must be 18+")

    # missing return
```

Correct:

```python
def clean_age(self):

    age = self.cleaned_data["age"]

    if age < 18:
        raise forms.ValidationError("Must be 18+")

    return age
```

---

# 33. Debugging Challenges

## Challenge 1

You receive:

```text
ImproperlyConfigured:
Creating a ModelForm without either the 'fields'
attribute or the 'exclude' attribute is prohibited
```

What is missing?

Answer:

```python
fields = [...]
```

or:

```python
exclude = [...]
```

---

## Challenge 2

You edit a student but Django creates a new student.

Why?

You probably forgot:

```python
instance=student
```

---

## Challenge 3

You use:

```python
form.save(commit=False)
```

but nothing appears in the database.

Why?

Because:

```python
commit=False
```

doesn't save the object.

You need:

```python
student.save()
```

---

## Challenge 4

You need to make sure:

```text
password == confirm_password
```

Should you use:

```python
clean_password()
```

or:

```python
clean()
```

Answer:

```python
clean()
```

because the validation depends on two fields.

---

# 34. Interview Questions

## Q1. What is a ModelForm?

A ModelForm is a Django form that is associated with a model and can automatically generate form fields from that model.

---

## Q2. Why use ModelForms?

They reduce duplicate code, provide model-based validation, and make it easier to create and update database objects.

---

## Q3. What is `Meta.model`?

It specifies which Django model the ModelForm is associated with.

Example:

```python
class Meta:
    model = Student
```

---

## Q4. What is `Meta.fields`?

It specifies which model fields should be included in the form.

---

## Q5. What is `fields = "__all__"`?

It tells Django to include all editable model fields in the ModelForm.

---

## Q6. What is `exclude`?

It specifies model fields that should not be included in the ModelForm.

---

## Q7. What does `form.save()` do?

For a ModelForm, it saves the form's model instance to the database.

---

## Q8. What is `commit=False`?

It creates the model instance without immediately saving it to the database.

Example:

```python
student = form.save(commit=False)
```

You can modify the object and later call:

```python
student.save()
```

---

## Q9. What is `cleaned_data`?

It contains the validated and cleaned form data after successful validation.

---

## Q10. What is `clean_<field>()`?

It is a method used to add custom validation for an individual form field.

Example:

```python
def clean_age(self):
```

---

## Q11. What is `clean()`?

It performs form-wide validation, especially when validation depends on multiple fields.

---

## Q12. Difference between `clean_age()` and `clean()`?

```text
clean_age()
    ↓
Single field validation
```

```text
clean()
    ↓
Multiple-field/form-wide validation
```

---

## Q13. Why do we use `instance=`?

To bind a ModelForm to an existing model object, allowing the form to update that object.

---

## Q14. How do you update an existing model using a ModelForm?

```python
student = Student.objects.get(id=1)

form = StudentForm(
    request.POST,
    instance=student
)

if form.is_valid():
    form.save()
```

---

## Q15. What is PRG?

PRG stands for:

> Post/Redirect/Get

It is a pattern where a successful POST is followed by a redirect to a GET request.

---

# 35. Day 16 Cheat Sheet

```text
ModelForm
    ↓
forms.ModelForm
```

```python
class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ["name", "email", "age", "course"]
```

### Validate

```python
if form.is_valid():
```

### Cleaned data

```python
form.cleaned_data
```

### Save

```python
form.save()
```

### Save without database commit

```python
form.save(commit=False)
```

### Single-field validation

```python
def clean_age(self):
```

### Multi-field validation

```python
def clean(self):
```

### Update

```python
StudentForm(
    request.POST,
    instance=student
)
```

### Redirect

```python
return redirect("student_list")
```

---

# 36. Day 16 Mental Model

Remember this:

```text
                Model
                  ↓
              ModelForm
                  ↓
             HTML Form
                  ↓
             User Input
                  ↓
              POST Data
                  ↓
             is_valid()
                  ↓
             cleaned_data
                  ↓
              form.save()
                  ↓
              Database
```

For updating:

```text
Existing Object
      ↓
instance=object
      ↓
ModelForm
      ↓
Validation
      ↓
save()
      ↓
Database UPDATE
```

---

# 37. Day 16 Practical Task

Build a **Student Registration Form** using a ModelForm.

Requirements:

### Model

```text
name
email
age
course
```

### Form

Use:

```python
forms.ModelForm
```

### Validation

Make sure:

```text
age >= 18
```

### Create

Save the student to the database.

### Update

Allow an existing student to be edited.

### Validation challenge

Add another rule:

```text
course cannot be empty
```

### Bonus

Use:

```python
get_object_or_404()
```

when retrieving a student for editing.

---

# 38. Day 16 Checklist

Before moving forward, make sure you can explain:

* [ ] What is a ModelForm?
* [ ] Why use ModelForm?
* [ ] What is `Meta.model`?
* [ ] What is `Meta.fields`?
* [ ] What is `exclude`?
* [ ] What does `form.save()` do?
* [ ] What does `commit=False` do?
* [ ] What is `cleaned_data`?
* [ ] What is `clean_<field>()`?
* [ ] What is `clean()`?
* [ ] Difference between `clean_<field>()` and `clean()`
* [ ] What is `instance=`?
* [ ] How to create a record using ModelForm?
* [ ] How to update a record using ModelForm?
* [ ] What is PRG?
* [ ] Why use `redirect()` after POST?

---

# 🚀 Connection to Day 17

Day 16 gives us:

```text
ModelForm
+
Validation
+
Create
+
Update
```

Day 17 combines everything into:

```text
                 Django CRUD

Create ────────┐
               │
Read ──────────┤
               ├──→ Student Management System
Update ────────┤
               │
Delete ────────┘
```

The next major concept is:

**Day 17 — Complete Django CRUD Application**

We will connect:

```text
Models
+
ORM
+
ModelForms
+
Validation
+
Views
+
URLs
+
Templates
+
Database
```

into one complete application.
