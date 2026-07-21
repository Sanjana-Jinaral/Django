# Day 10 - Django Models & ORM

> **Course:** Django Bootcamp
> **Day:** 10
> **Topic:** Models, Database, ORM & Migrations

---

# 🎯 Learning Objectives

* Understand what a Database is.
* Learn what a Django Model is.
* Understand ORM (Object Relational Mapping).
* Create your first Model.
* Learn Migrations.
* Understand `makemigrations` and `migrate`.
* Learn common Model Fields.
* Prepare for interview questions.

---

# 📘 What is a Database?

## Definition (Interview)

A **Database** is an organized collection of related data that allows storing, retrieving, updating, and deleting information efficiently.

## Simple Definition

A database stores application data in tables.

### Example

| ID | Name    | Age |
| -- | ------- | --- |
| 1  | Sanjana | 22  |
| 2  | Rahul   | 21  |
| 3  | Priya   | 20  |

---

# 📘 What is a Model?

## Definition (Interview)

A **Model** is a Python class that defines the structure of a database table.

## Simple Definition

A Model tells Django what the database table should look like.

### Example

```python
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
```

### Database Table Created

| id | name    | age |
| -- | ------- | --- |
| 1  | Sanjana | 22  |
| 2  | Rahul   | 21  |

---

# 📘 What is ORM?

## ORM = Object Relational Mapping

## Definition (Interview)

ORM is a technique that allows developers to interact with the database using Python objects instead of writing SQL queries directly.

## Without ORM

```sql
SELECT * FROM student;
```

## With ORM

```python
Student.objects.all()
```

---

# 📘 Advantages of ORM

* No need to write SQL for common operations.
* Database-independent.
* Cleaner and more readable code.
* Reduces SQL errors.
* Improves developer productivity.

---

# 📘 Model Syntax

```python
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name
```

---

# 📘 Understanding the Code

### `class Student(models.Model):`

Creates a Django Model.

---

### `CharField`

```python
name = models.CharField(max_length=100)
```

Stores short text.

**`max_length` is mandatory.**

---

### `IntegerField`

```python
age = models.IntegerField()
```

Stores integer values.

---

### `__str__()`

```python
def __str__(self):
    return self.name
```

Controls how the object is displayed in the Django Admin and Django Shell.

Without `__str__()`:

```text
Student object (1)
```

With `__str__()`:

```text
Sanjana
```

---

# 📘 Common Model Fields

| Field           | Purpose         |
| --------------- | --------------- |
| `CharField`     | Short text      |
| `TextField`     | Long text       |
| `IntegerField`  | Integer numbers |
| `FloatField`    | Decimal numbers |
| `BooleanField`  | True / False    |
| `DateField`     | Date            |
| `DateTimeField` | Date and Time   |
| `EmailField`    | Email address   |
| `ImageField`    | Image files     |
| `FileField`     | File uploads    |

---

# 📘 Migrations

After creating or modifying a Model, Django does **not** update the database automatically.

You must create and apply migrations.

---

# 📘 Step 1 - Create Migration

```bash
python manage.py makemigrations
```

### Purpose

Creates migration files describing the changes made to Models.

---

# 📘 Step 2 - Apply Migration

```bash
python manage.py migrate
```

### Purpose

Applies migration files and creates/updates database tables.

---

# 📘 Migration Flow

```text
Model
   │
   ▼
python manage.py makemigrations
   │
   ▼
Migration File
   │
   ▼
python manage.py migrate
   │
   ▼
Database Table
```

---

# 📘 What is a Migration?

## Definition (Interview)

A **Migration** is a version-controlled record of changes made to Django Models. Django uses migration files to update the database schema.

---

# 📘 How Django Uses ORM

### Model

```python
class Student(models.Model):
    name = models.CharField(max_length=100)
```

### Django Internally Generates SQL

```sql
CREATE TABLE student (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100)
);
```

Developers write Python code, and Django generates the SQL automatically.

---

# 📘 Difference Between `makemigrations` and `migrate`

| `makemigrations`                   | `migrate`                               |
| ---------------------------------- | --------------------------------------- |
| Creates migration files            | Applies migration files to the database |
| No database changes                | Updates the database                    |
| Generates Python migration scripts | Executes SQL generated from migrations  |

---

# 📋 Quick Revision

* Database → Stores data.
* Model → Defines a database table.
* ORM → Uses Python instead of SQL.
* Migration → Tracks database schema changes.
* `makemigrations` → Creates migration files.
* `migrate` → Updates the database.

---

# 🐞 Debugging Notes

## 1. Forgot `makemigrations`

### Problem

Created a model but did not run:

```bash
python manage.py makemigrations
```

### Result

No migration file is created.

The database schema remains unchanged.

---

## 2. Forgot `migrate`

### Problem

Ran:

```bash
python manage.py makemigrations
```

but forgot:

```bash
python manage.py migrate
```

### Result

Migration file exists, but the database table is **not** created.

---

## 3. Missing `max_length`

```python
name = models.CharField()
```

### Error

Django raises an error because `CharField` requires the `max_length` argument.

---

## 4. Forgot to Import Models

```python
class Student(models.Model):
```

Without:

```python
from django.db import models
```

### Result

Python raises a `NameError` because `models` is undefined.

---

## 5. Changed a Model but Did Not Migrate

Example:

```python
age = models.IntegerField()
```

added after the initial migration.

### Result

The model and database become out of sync until new migrations are created and applied.

---

# 🎤 Interview Questions & Answers

## 1. What is a Model?

**Answer:** A Model is a Python class that defines the structure of a database table.

---

## 2. What is a Database?

**Answer:** A Database is an organized collection of related data used to store and manage application information.

---

## 3. What is ORM?

**Answer:** ORM (Object Relational Mapping) allows developers to interact with databases using Python objects instead of writing SQL queries.

---

## 4. Why do we use Models?

**Answer:** Models define the database schema and provide an easy way to work with database records.

---

## 5. What is a Migration?

**Answer:** A Migration is a version-controlled file that records changes made to Models and updates the database schema.

---

## 6. Difference between `makemigrations` and `migrate`?

**Answer:**

* `makemigrations` creates migration files.
* `migrate` applies those migrations to the database.

---

## 7. What is `__str__()`?

**Answer:** It returns a human-readable string representation of a model object.

---

## 8. What is `CharField`?

**Answer:** A field used to store short text. It requires the `max_length` parameter.

---

## 9. What is `IntegerField`?

**Answer:** A field used to store integer values.

---

## 10. Why is ORM better than writing raw SQL?

**Answer:** ORM is database-independent, easier to read, safer, and reduces the amount of SQL developers need to write.

---

## 11. What happens if you modify a Model?

**Answer:** Create a new migration using `makemigrations`, then apply it using `migrate`.

---

## 12. What is the purpose of `__str__()` in the Django Admin?

**Answer:** It displays meaningful object names instead of generic text like `Student object (1)`.

---

# 💻 Practical Tasks

* Create a `Student` Model.
* Create an `Employee` Model.
* Run `python manage.py makemigrations`.
* Run `python manage.py migrate`.
* Open the database and verify the tables are created.

---

# 📝 Homework

1. Explain Database, Model, and ORM in your own words.
2. Create a `Book` Model with:

   * Title
   * Author
   * Price
   * Published Year
3. Generate and apply migrations.
4. Observe the generated migration file.

---

# ⭐ Quick Cheat Sheet

| Topic            | Remember                               |
| ---------------- | -------------------------------------- |
| Database         | Stores application data                |
| Model            | Defines a database table               |
| ORM              | Python objects instead of SQL          |
| `CharField`      | Short text (requires `max_length`)     |
| `IntegerField`   | Integer numbers                        |
| `__str__()`      | Human-readable object representation   |
| `makemigrations` | Creates migration files                |
| `migrate`        | Applies migrations to the database     |
| Migration        | Tracks model changes                   |
| Change Model     | Run `makemigrations` + `migrate` again |

---

# 🚀 Day 10 Summary

* Learned Databases.
* Created Models.
* Understood ORM.
* Learned common Model Fields.
* Created and applied Migrations.
* Understood the difference between `makemigrations` and `migrate`.
* Prepared interview questions.

---

## ✅ Day 10 Status

**Completed ✔️**



💡 Memory Trick

Whenever you create or modify a model, remember this sequence:

Step 1 ➜ Edit models.py
          ↓
Step 2 ➜ python manage.py makemigrations
          ↓
Step 3 ➜ python manage.py migrate
          ↓
Step 4 ➜ Database Updated ✅

I like to remember it as:

Model → Migration → Database

If you skip any step, the database won't match your model.