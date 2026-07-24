# Day 12 - Django QuerySets & ORM CRUD Operations

> **Course:** Django Bootcamp
> **Day:** 12
> **Topic:** Django ORM, QuerySets & CRUD Operations

---

# 🎯 Learning Objectives

* Understand QuerySets.
* Learn Django ORM CRUD operations.
* Learn `objects.create()`.
* Learn `objects.all()`.
* Learn `objects.get()`.
* Learn `objects.filter()`.
* Learn `save()`.
* Learn `delete()`.
* Prepare for interview questions.

---

# 📘 What is Django ORM?

## Definition (Interview)

**ORM (Object Relational Mapping)** is a technique that allows developers to interact with a database using Python objects instead of writing SQL queries directly.

## Simple Definition

ORM acts as a bridge between Python code and the database.

Instead of writing SQL:

```sql
SELECT * FROM student;
```

We write:

```python
Student.objects.all()
```

---

# 📘 What is a QuerySet?

## Definition (Interview)

A **QuerySet** is a collection of model objects returned from the database using Django ORM.

## Simple Definition

A QuerySet is like a list of database records.

Example:

```python
Student.objects.all()
```

Returns:

```text
<QuerySet [Student1, Student2, Student3]>
```

---

# 📘 Model Manager (`objects`)

Every Django model has a default manager called **`objects`**.

Example:

```python
Student.objects
```

The manager provides methods to interact with the database.

---

# 📘 CRUD Operations

CRUD represents the four basic database operations.

| Operation | Meaning |
| --------- | ------- |
| C         | Create  |
| R         | Read    |
| U         | Update  |
| D         | Delete  |

---

# 📘 CREATE

## Method 1 (Recommended)

```python
Student.objects.create(
    name="Sanjana",
    age=22
)
```

This creates and saves the object in one step.

---

## Method 2

```python
student = Student(
    name="Rahul",
    age=21
)

student.save()
```

This creates the object first and saves it using `save()`.

---

# 📘 READ

## Retrieve All Records

```python
students = Student.objects.all()
```

Returns all student records.

---

## Retrieve One Record

```python
student = Student.objects.get(id=1)
```

Returns a single object.

⚠️ Raises an exception if no matching record exists.

---

# 📘 FILTER

Retrieve matching records.

```python
students = Student.objects.filter(age=22)
```

Example:

```python
students = Student.objects.filter(name="Sanjana")
```

Returns a QuerySet.

---

# 📘 UPDATE

```python
student = Student.objects.get(id=1)

student.age = 23

student.save()
```

Flow:

```text
Get Object
      ↓
Modify Field
      ↓
save()
      ↓
Database Updated
```

---

# 📘 DELETE

```python
student = Student.objects.get(id=1)

student.delete()
```

Deletes the record permanently.

---

# 📘 CRUD Summary

| Operation | ORM Method         |
| --------- | ------------------ |
| Create    | `objects.create()` |
| Read All  | `objects.all()`    |
| Read One  | `objects.get()`    |
| Filter    | `objects.filter()` |
| Update    | `save()`           |
| Delete    | `delete()`         |

---

# 📘 Difference Between `get()` and `filter()`

| `get()`                                     | `filter()`                                     |
| ------------------------------------------- | ---------------------------------------------- |
| Returns one object                          | Returns a QuerySet                             |
| Used for unique records                     | Used for multiple records                      |
| Raises `DoesNotExist` if no record is found | Returns an empty QuerySet if no record matches |

---

# 📘 Difference Between `create()` and `save()`

| `create()`                              | `save()`                                   |
| --------------------------------------- | ------------------------------------------ |
| Creates and saves an object in one step | Saves a new or existing object             |
| Used for inserting new records quickly  | Used after creating or modifying an object |

---

# 📘 Common QuerySet Methods

### Retrieve All Records

```python
Student.objects.all()
```

---

### Retrieve One Record

```python
Student.objects.get(id=1)
```

---

### Filter Records

```python
Student.objects.filter(age=22)
```

---

### Save Changes

```python
student.save()
```

---

### Delete Record

```python
student.delete()
```

---

# 📘 CRUD Workflow

```text
User
   │
   ▼
View
   │
   ▼
ORM (QuerySet)
   │
   ▼
Database
```

---

# 📘 Real-World Example

### E-Commerce Website

* Create → Place an order
* Read → View orders
* Update → Change shipping address
* Delete → Cancel an order

---

# 📋 Quick Revision

* ORM → Python instead of SQL.
* QuerySet → Collection of database objects.
* `objects` → Model manager.
* `create()` → Insert.
* `all()` → Retrieve all records.
* `get()` → Retrieve one object.
* `filter()` → Retrieve matching records.
* `save()` → Save changes.
* `delete()` → Remove records.

---

# 🐞 Debugging Notes

## 1. `get()` Record Not Found

```python
Student.objects.get(id=100)
```

### Result

Raises:

```text
Student.DoesNotExist
```

because no matching record exists.

---

## 2. `filter()` No Matching Record

```python
Student.objects.filter(age=500)
```

### Result

Returns:

```text
<QuerySet []>
```

An empty QuerySet (no exception).

---

## 3. Forgot `save()`

```python
student = Student.objects.get(id=1)

student.age = 30
```

### Result

The change exists only in memory.

The database is **not updated** until:

```python
student.save()
```

---

## 4. Using `get()` for Multiple Records

```python
Student.objects.get(age=22)
```

### Result

If multiple students have age 22, Django raises:

```text
MultipleObjectsReturned
```

Use `filter()` instead.

---

## 5. Calling `delete()` Accidentally

```python
student.delete()
```

### Result

The record is permanently removed from the database.

---

# 🎤 Interview Questions & Answers

## 1. What is ORM?

**Answer:** ORM (Object Relational Mapping) allows developers to interact with databases using Python objects instead of writing SQL queries.

---

## 2. What is a QuerySet?

**Answer:** A QuerySet is a collection of model objects retrieved from the database.

---

## 3. What does `objects.all()` do?

**Answer:** It retrieves all records from a model's database table.

---

## 4. What does `objects.get()` do?

**Answer:** It retrieves a single object matching the given condition. If no record exists or multiple records match, it raises an exception.

---

## 5. What does `objects.filter()` do?

**Answer:** It retrieves all objects matching the given condition and returns a QuerySet.

---

## 6. Difference between `get()` and `filter()`?

**Answer:**

* `get()` returns one object and may raise exceptions.
* `filter()` returns a QuerySet and returns an empty QuerySet if nothing matches.

---

## 7. Difference between `create()` and `save()`?

**Answer:**

* `create()` creates and saves an object in one step.
* `save()` saves a new object or updates an existing one.

---

## 8. What is `save()`?

**Answer:** It saves changes made to a model instance in the database.

---

## 9. What is `delete()`?

**Answer:** It permanently removes a record from the database.

---

## 10. What is the default model manager in Django?

**Answer:** `objects`

---

## 11. Why does `filter()` return a QuerySet?

**Answer:** Because multiple records may satisfy the given condition.

---

## 12. What happens if `get()` finds no matching record?

**Answer:** Django raises a `DoesNotExist` exception.

---

# 💻 Practical Tasks

Using Django Shell:

```bash
python manage.py shell
```

Practice:

* Create 5 students.
* Display all students.
* Filter students by age.
* Retrieve one student by ID.
* Update one student's age.
* Delete one student.

---

# 📝 Homework

1. Explain ORM in your own words.
2. Explain QuerySet.
3. Write the difference between `get()` and `filter()`.
4. Write the difference between `create()` and `save()`.
5. Practice all CRUD operations in the Django shell.

---

# ⭐ Quick Cheat Sheet

| Topic                    | Remember                    |
| ------------------------ | --------------------------- |
| ORM                      | Python instead of SQL       |
| QuerySet                 | Collection of model objects |
| `objects`                | Default model manager       |
| `create()`               | Create & save object        |
| `all()`                  | Retrieve all records        |
| `get()`                  | Retrieve one object         |
| `filter()`               | Retrieve matching records   |
| `save()`                 | Save changes                |
| `delete()`               | Delete record               |
| `get()` No Match         | `DoesNotExist`              |
| `get()` Multiple Matches | `MultipleObjectsReturned`   |
| `filter()` No Match      | Empty QuerySet              |

---

# 🚀 Day 12 Summary

* Learned Django ORM.
* Understood QuerySets.
* Performed CRUD operations using ORM.
* Learned the difference between `get()` and `filter()`.
* Learned the difference between `create()` and `save()`.
* Practiced debugging scenarios.
* Prepared interview questions.

---

## ✅ Day 12 Status

**Completed ✔️**
