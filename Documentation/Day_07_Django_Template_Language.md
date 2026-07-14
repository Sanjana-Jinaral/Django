# Day 07 - Django Template Language (DTL)

> **Course:** Django Bootcamp
> **Day:** 07
> **Topic:** Django Template Language (DTL)

---

# 🎯 Learning Objectives

* Understand Django Template Language (DTL).
* Learn Template Variables.
* Learn Template Tags.
* Use `if`, `elif`, `else`.
* Use `for` loops.
* Understand `forloop.counter`.
* Learn Template Filters.
* Learn Template Comments.
* Prepare for Django interview questions.

---

# 📘 What is Django Template Language (DTL)?

## Definition (Interview)

**Django Template Language (DTL)** is Django's built-in template language used to display dynamic data and perform simple presentation logic inside HTML templates.

## Simple Definition

DTL makes HTML pages dynamic by displaying data received from Django Views.

Without DTL, HTML pages are static.

---

# 📘 Why Do We Use DTL?

* Display dynamic data.
* Perform simple logic.
* Keep HTML clean.
* Separate business logic from presentation.
* Make templates reusable and maintainable.

---

# 📘 Template Variables

Template Variables display data passed from the View.

## Syntax

```django
{{ variable_name }}
```

### Example

### views.py

```python
from django.shortcuts import render

def home(request):
    context = {
        "name": "Sanjana",
        "age": 22,
        "city": "Bengaluru"
    }
    return render(request, "students/home.html", context)
```

### home.html

```django
<h1>{{ name }}</h1>
<p>{{ age }}</p>
<p>{{ city }}</p>
```

Output

```text
Sanjana
22
Bengaluru
```

---

# 📘 Template Tags

Template Tags allow simple programming logic inside HTML.

## Syntax

```django
{% tag %}
```

Examples:

```django
{% if %}
{% for %}
{% comment %}
```

---

# 📘 if Statement

```django
{% if age >= 18 %}
    Adult
{% endif %}
```

---

# 📘 if...else

```django
{% if age >= 18 %}
    Adult
{% else %}
    Minor
{% endif %}
```

---

# 📘 if...elif...else

```django
{% if marks >= 90 %}
    Grade A
{% elif marks >= 75 %}
    Grade B
{% else %}
    Grade C
{% endif %}
```

---

# 📘 for Loop

### views.py

```python
context = {
    "students": ["Rahul", "Sanjana", "Amit"]
}
```

### home.html

```django
{% for student in students %}
    {{ student }}
{% endfor %}
```

Output

```text
Rahul
Sanjana
Amit
```

---

# 📘 forloop Variables

| Variable           | Description                            |
| ------------------ | -------------------------------------- |
| `forloop.counter`  | Starts counting from **1**             |
| `forloop.counter0` | Starts counting from **0**             |
| `forloop.first`    | Returns `True` for the first iteration |
| `forloop.last`     | Returns `True` for the last iteration  |

### Example

```django
{% for student in students %}
{{ forloop.counter }}. {{ student }}
{% endfor %}
```

Output

```text
1. Rahul
2. Sanjana
3. Amit
```

---

# 📘 Template Filters

Filters modify the displayed value.

## Syntax

```django
{{ variable|filter }}
```

---

## upper

```django
{{ name|upper }}
```

Output

```text
SANJANA
```

---

## lower

```django
{{ name|lower }}
```

Output

```text
sanjana
```

---

## title

```django
{{ course|title }}
```

Output

```text
Python Full Stack
```

---

## length

```django
{{ students|length }}
```

Output

```text
3
```

---

## default

```django
{{ city|default:"Bengaluru" }}
```

If `city` is not passed, output will be:

```text
Bengaluru
```

---

# 📘 Template Comments

## Single-line Comment

```django
{# This is a comment #}
```

---

## Multi-line Comment

```django
{% comment %}
This comment will not be displayed.
{% endcomment %}
```

Comments are ignored when rendering the page.

---

# 📘 Difference Between `{{ }}` and `{% %}`

| `{{ }}`            | `{% %}`                                   |
| ------------------ | ----------------------------------------- |
| Displays data      | Performs logic                            |
| Used for variables | Used for tags like `if`, `for`, `comment` |

Example:

```django
{{ name }}
```

```django
{% if age >= 18 %}
```

---

# 📋 Quick Revision

* DTL = Makes HTML dynamic.
* `{{ }}` = Display variables.
* `{% %}` = Execute template logic.
* Filters = Modify output.
* `forloop.counter` = Starts from **1**.
* `forloop.counter0` = Starts from **0**.

---

# 🐞 Debugging Notes

## 1. Wrong Variable Name

### Context

```python
{
    "name": "Sanjana"
}
```

### Template

```django
{{ Name }}
```

### Result

Nothing is displayed.

### Reason

Template variables are **case-sensitive**.

---

## 2. Forgot `{% endfor %}`

```django
{% for student in students %}
    {{ student }}
```

### Error

```text
TemplateSyntaxError
```

### Reason

Every `for` block must end with `{% endfor %}`.

---

## 3. Forgot `{% endif %}`

```django
{% if age >= 18 %}
Adult
```

### Error

```text
TemplateSyntaxError
```

### Reason

Every `if` block must end with `{% endif %}`.

---

## 4. Missing Context Variable

### Template

```django
{{ city }}
```

### Context

```python
{
    "name": "Sanjana"
}
```

### Result

Nothing is displayed.

Django does **not** raise an error by default for missing variables.

---

## 5. Difference Between `forloop.counter` and `forloop.counter0`

| Variable           | Output     |
| ------------------ | ---------- |
| `forloop.counter`  | 1, 2, 3... |
| `forloop.counter0` | 0, 1, 2... |

---

# 🎤 Interview Questions & Answers

## 1. What is Django Template Language (DTL)?

**Answer:** DTL is Django's built-in template language used to display dynamic data and perform simple presentation logic inside HTML templates.

---

## 2. Why do we use DTL?

**Answer:** To display dynamic content while keeping business logic separate from HTML.

---

## 3. What is the difference between `{{ }}` and `{% %}`?

**Answer:**

* `{{ }}` displays variables.
* `{% %}` performs logic such as loops and conditions.

---

## 4. What are Template Variables?

**Answer:** Variables used to display Context data in HTML.

---

## 5. What are Template Tags?

**Answer:** Special tags that perform logic like `if`, `for`, and `comment`.

---

## 6. What are Template Filters?

**Answer:** Filters modify or format displayed data.

---

## 7. Name five commonly used filters.

**Answer:**

* `upper`
* `lower`
* `title`
* `length`
* `default`

---

## 8. What is `forloop.counter`?

**Answer:** A built-in variable that starts counting loop iterations from **1**.

---

## 9. What is `forloop.counter0`?

**Answer:** A built-in variable that starts counting loop iterations from **0**.

---

## 10. What happens if a variable is missing from the Context?

**Answer:** Django displays an empty value by default instead of raising an error.

---

## 11. What happens if `{% endif %}` or `{% endfor %}` is missing?

**Answer:** Django raises a **TemplateSyntaxError**.

---

## 12. Should business logic be written inside Templates?

**Answer:** No. Business logic should be written in **Views**. Templates should only handle presentation logic.

---

# 💻 Practical Tasks

* Display your Name, Age, and City using template variables.
* Create an eligibility check using `{% if %}`.
* Display five programming languages using `{% for %}`.
* Show serial numbers using `forloop.counter`.
* Apply `upper`, `lower`, `title`, `length`, and `default` filters.

---

# 📝 Homework

1. Explain DTL in your own words.
2. Write the difference between Variables and Tags.
3. Practice all Template Filters.
4. Create a page showing a list of your skills using a `for` loop.

---

# ⭐ Quick Cheat Sheet

| Topic                      | Remember                             |
| -------------------------- | ------------------------------------ |
| DTL                        | Makes HTML dynamic                   |
| `{{ }}`                    | Display variables                    |
| `{% %}`                    | Logic (if, for, comment)             |
| `upper`                    | Uppercase text                       |
| `lower`                    | Lowercase text                       |
| `title`                    | Title Case                           |
| `length`                   | Count items                          |
| `default`                  | Default value if variable is missing |
| `forloop.counter`          | Starts from 1                        |
| `forloop.counter0`         | Starts from 0                        |
| Missing Variable           | Displays empty output                |
| Missing `endif` / `endfor` | `TemplateSyntaxError`                |

---

# 🚀 Day 07 Summary

* Learned Django Template Language (DTL).
* Used Template Variables and Tags.
* Implemented `if`, `elif`, `else`, and `for` loops.
* Learned `forloop.counter`.
* Applied Template Filters.
* Added Template Comments.
* Practiced debugging scenarios.
* Prepared interview questions.

---

## ✅ Day 07 Status

**Completed ✔️**


- 🌐 URL issue → Often 404
- 🐍 Python code issue → Often TypeError, NameError, etc.
- 📄 Template syntax issue → Often TemplateSyntaxError
- 📦 Missing context variable → Usually empty output or a false condition (not a 404)