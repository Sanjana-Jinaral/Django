# Day 08 - Django Template Inheritance

> **Course:** Django Bootcamp
> **Day:** 08
> **Topic:** Template Inheritance, `extends`, `block`, `include`

---

# 🎯 Learning Objectives

* Understand Template Inheritance.
* Learn the DRY Principle.
* Create `base.html`.
* Use `{% extends %}`.
* Use `{% block %}` and `{% endblock %}`.
* Learn `{% include %}`.
* Build reusable layouts.
* Prepare for Django interview questions.

---

# 📘 What is Template Inheritance?

## Definition (Interview)

**Template Inheritance** is a Django feature that allows child templates to inherit the layout of a parent template using the `extends` and `block` tags.

## Simple Definition

Instead of writing the same HTML (Navbar, Footer, etc.) on every page, we create one common template (`base.html`) and let other pages reuse it.

---

# 📘 Why Do We Need Template Inheritance?

Without Template Inheritance:

* Duplicate HTML code
* Difficult maintenance
* Time-consuming updates

With Template Inheritance:

* Reusable layout
* Clean code
* Easy maintenance
* Better scalability

---

# 📘 DRY Principle

## DRY = Don't Repeat Yourself

The DRY principle means **avoid writing the same code multiple times**.

Instead of copying the same Navbar and Footer into every page, write them once and reuse them.

---

# 📘 Parent Template (`base.html`)

```html
<!DOCTYPE html>
<html>
<head>
    <title>Django Bootcamp</title>
</head>
<body>

<header>
    <h2>My Website</h2>
</header>

{% block content %}
{% endblock %}

<footer>
    <p>© 2026 My Website</p>
</footer>

</body>
</html>
```

### Purpose

`base.html` contains the common layout shared by all pages.

---

# 📘 Child Template

### `home.html`

```django
{% extends "students/base.html" %}

{% block content %}

<h1>Welcome to Home Page</h1>

{% endblock %}
```

Output:

```text
My Website

Welcome to Home Page

© 2026 My Website
```

---

# 📘 Another Child Template

### `about.html`

```django
{% extends "students/base.html" %}

{% block content %}

<h1>About Us</h1>

{% endblock %}
```

Only the content changes. The Navbar and Footer come from `base.html`.

---

# 📘 Multiple Blocks

A parent template can contain multiple blocks.

### `base.html`

```django
<title>{% block title %}My Website{% endblock %}</title>

<body>

{% block content %}
{% endblock %}

</body>
```

### `home.html`

```django
{% extends "students/base.html" %}

{% block title %}
Home
{% endblock %}

{% block content %}
<h1>Welcome</h1>
{% endblock %}
```

---

# 📘 `{% extends %}`

## Definition

The `extends` tag tells Django that the current template inherits from another template.

### Syntax

```django
{% extends "students/base.html" %}
```

### Important Rule

* `extends` should be the **first template tag** in the child template.

---

# 📘 `{% block %}`

## Definition

A block is a placeholder in the parent template that child templates can replace.

### Syntax

```django
{% block content %}
{% endblock %}
```

---

# 📘 `{% include %}`

## Definition

The `include` tag inserts another template into the current template.

It is useful for reusable components like:

* Navbar
* Footer
* Sidebar
* Header

### Example

`navbar.html`

```html
<nav>
    <a href="/">Home</a>
    <a href="/about/">About</a>
</nav>
```

Use it in `base.html`:

```django
{% include "students/navbar.html" %}
```

---

# 📘 Difference Between `extends` and `include`

| `extends`                              | `include`                          |
| -------------------------------------- | ---------------------------------- |
| Inherits a complete parent template    | Inserts a small template/component |
| Used for page layout                   | Used for reusable sections         |
| Normally used once in a child template | Can be used multiple times         |

---

# 📘 Recommended Folder Structure

```text
students/
│
├── templates/
│   └── students/
│       ├── base.html
│       ├── navbar.html
│       ├── footer.html
│       ├── home.html
│       ├── about.html
│       └── contact.html
│
├── views.py
├── urls.py
└── models.py
```

---

# 📘 Request Flow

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
home.html
   │
   ▼
extends base.html
   │
   ▼
Final HTML
   │
   ▼
Browser
```

---

# 📋 Quick Revision

* `base.html` = Parent template
* `extends` = Inherit a parent template
* `block` = Placeholder for child content
* `include` = Insert reusable templates
* DRY = Don't Repeat Yourself

---

# 🐞 Debugging Notes

## 1. Forgot `{% extends %}`

### Problem

The child template does not inherit the parent layout.

### Result

Only the child template content is displayed.

---

## 2. Block Names Do Not Match

### Parent

```django
{% block content %}
{% endblock %}
```

### Child

```django
{% block body %}
{% endblock %}
```

### Result

The parent's `content` block is not replaced because the block names are different.

---

## 3. Forgot `{% endblock %}`

### Error

```text
TemplateSyntaxError
```

Every block must end with `{% endblock %}`.

---

## 4. Wrong Template Path

```django
{% extends "base.html" %}
```

If the file is inside:

```text
students/templates/students/base.html
```

Correct:

```django
{% extends "students/base.html" %}
```

---

## 5. `extends` Not Written First

If another template tag appears before `extends`, Django raises a `TemplateSyntaxError`.

---

# 🎤 Interview Questions & Answers

## 1. What is Template Inheritance?

**Answer:** Template Inheritance allows child templates to reuse the layout of a parent template using `extends` and `block`.

---

## 2. Why do we use Template Inheritance?

**Answer:** To avoid duplicate code, improve maintainability, and follow the DRY principle.

---

## 3. What is `base.html`?

**Answer:** A parent template that contains the common layout shared by multiple pages.

---

## 4. What does `{% extends %}` do?

**Answer:** It tells Django that the current template inherits from another template.

---

## 5. What is a `{% block %}`?

**Answer:** A placeholder in the parent template that child templates can override.

---

## 6. What does `{% include %}` do?

**Answer:** It inserts another template into the current template.

---

## 7. Difference between `extends` and `include`?

**Answer:**

* `extends` inherits an entire template layout.
* `include` inserts a reusable component.

---

## 8. What is the DRY Principle?

**Answer:** DRY stands for **Don't Repeat Yourself**. It encourages reusing code instead of duplicating it.

---

## 9. What happens if block names do not match?

**Answer:** The parent block is not replaced, so the expected content is not displayed.

---

## 10. Can a child template extend multiple parent templates?

**Answer:** No. A child template can extend only **one** parent template.

---

## 11. Can a template have multiple blocks?

**Answer:** Yes. A template can contain multiple blocks such as `title`, `content`, and `sidebar`.

---

## 12. Why is Template Inheritance important in large projects?

**Answer:** It reduces duplicate code, simplifies maintenance, and makes the project easier to manage.

---

# 💻 Practical Tasks

* Create `base.html`.
* Add a Navbar and Footer.
* Create `home.html`, `about.html`, and `contact.html`.
* Use `{% extends %}` in all pages.
* Use `{% include %}` for the Navbar.

---

# 📝 Homework

1. Explain Template Inheritance in your own words.
2. Explain the DRY Principle.
3. Create three pages using a single `base.html`.
4. Add a reusable Navbar using `{% include %}`.

---

# ⭐ Quick Cheat Sheet

| Topic                | Remember                      |
| -------------------- | ----------------------------- |
| Template Inheritance | Reuse parent layout           |
| `base.html`          | Parent template               |
| `{% extends %}`      | Inherit parent template       |
| `{% block %}`        | Replace specific content      |
| `{% endblock %}`     | End a block                   |
| `{% include %}`      | Insert reusable template      |
| DRY                  | Don't Repeat Yourself         |
| Child Template       | Extends one parent template   |
| Block Names          | Must match parent block names |
| Missing `endblock`   | `TemplateSyntaxError`         |

---

# 🚀 Day 08 Summary

* Learned Template Inheritance.
* Created reusable layouts with `base.html`.
* Used `{% extends %}` and `{% block %}`.
* Reused components with `{% include %}`.
* Followed the DRY Principle.
* Practiced debugging scenarios.
* Prepared interview questions.

---

## ✅ Day 08 Status

**Completed ✔️**
