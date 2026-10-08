# Day 14 - Django Template Filters & Template Tags

> **Course:** Django Software Engineer Roadmap  
> **Day:** 14  
> **Topic:** Template Filters and Template Tags

---

# 🎯 Learning Objectives

By the end of Day 14, you should understand:

- What are Template Filters?
- What are Template Tags?
- Difference between Filters and Tags
- Common built-in filters
- Filter chaining
- Common template tags
- `if`
- `for`
- `include`
- `extends`
- `block`
- `csrf_token`
- `forloop.counter`

---

# 1. Django Template

A Django Template is an HTML file that can contain:

- HTML
- Variables
- Template Filters
- Template Tags

Example:

```django
<h1>Hello {{ name }}</h1>

If:

name = "Sanjana"

Output:

Hello Sanjana
2. Template Filters
Definition

A Template Filter modifies or transforms the value of a variable before displaying it.

Syntax
{{ variable|filter_name }}

Example:

{{ name|upper }}

If:

name = "sanjana"

Output:

SANJANA
3. Common Template Filters
3.1 upper

Converts text to uppercase.

{{ name|upper }}

Example:

sanjana

Output:

SANJANA
3.2 lower

Converts text to lowercase.

{{ name|lower }}

Output:

sanjana
3.3 title

Converts the first character of each word to uppercase.

{{ name|title }}

Example:

python programming

Output:

Python Programming
3.4 length

Returns the length of a string or the number of items in a collection.

{{ students|length }}

Example:

students = [student1, student2, student3]

Output:

3
3.5 default

Displays a default value when the variable is empty or unavailable.

{{ city|default:"Not Available" }}

If:

city = ""

Output:

Not Available
3.6 truncatechars

Limits the number of characters displayed.

{{ description|truncatechars:20 }}

Useful for displaying shortened descriptions.

3.7 date

Formats a date.

{{ created_at|date:"d M Y" }}

Example output:

26 Aug 2026
4. Chaining Filters

Multiple filters can be applied to the same variable.

Example:

{{ name|lower|title }}

Execution:

name
 ↓
lower
 ↓
title
 ↓
Output

Example:

SANJANA

Output:

Sanjana
5. Template Tags
Definition

Template Tags provide logic or perform actions inside Django templates.

Syntax
{% tag %}

Examples:

{% if students %}
{% for student in students %}
{% include "navbar.html" %}
6. if Tag

Used for conditional logic.

{% if students %}

    <p>Students Found</p>

{% else %}

    <p>No Students Found</p>

{% endif %}
7. for Tag

Used to loop through a collection.

{% for student in students %}

    <p>{{ student.name }}</p>

{% endfor %}
8. forloop.counter

Django provides useful loop variables.

Example:

{% for student in students %}

    <p>
        {{ forloop.counter }}. {{ student.name }}
    </p>

{% endfor %}

Output:

1. Sanjana
2. Rahul
3. Priya

forloop.counter starts from 1.

9. {% include %}

include allows us to reuse another template.

Example:

{% include "navbar.html" %}

Useful for reusable components such as:

Navbar
Footer
Sidebar
Alerts
Cards

Example project structure:

templates/
│
├── base.html
├── navbar.html
├── footer.html
│
└── students/
    └── students.html
10. {% extends %}

extends is used for template inheritance.

Example:

{% extends "base.html" %}

A child template can inherit the structure of base.html.

11. {% block %}

block defines an area that child templates can override.

base.html
<html>

<head>
    <title>{% block title %}My Website{% endblock %}</title>
</head>

<body>

    {% block content %}

    {% endblock %}

</body>

</html>
Child template
{% extends "base.html" %}

{% block title %}
Students
{% endblock %}

{% block content %}

<h1>Student List</h1>

{% endblock %}
12. {% csrf_token %}

Used to provide CSRF protection in Django forms.

Example:

<form method="POST">

    {% csrf_token %}

    <input type="text" name="name">

    <button type="submit">
        Submit
    </button>

</form>

CSRF stands for:

Cross-Site Request Forgery
13. Filters vs Template Tags
Filters	Template Tags
Modify values	Perform logic/actions
Used with {{ }}	Used with {% %}
Usually operate on a value	Can control template behavior
Example: upper	Example: if
Example: length	Example: for
Example: title	Example: include
Easy Memory Trick
Filters → Modify Values

Tags → Perform Actions / Logic
14. Important Django Template Syntax
Variables
{{ variable }}

Example:

{{ student.name }}
Filters
{{ variable|filter }}

Example:

{{ student.name|upper }}
Template Tags
{% tag %}

Example:

{% if student %}
15. Real-World Example
{% extends "base.html" %}

{% block content %}

<h2>Students</h2>

{% if students %}

    <ul>

    {% for student in students %}

        <li>
            {{ forloop.counter }}.
            {{ student.name|title }}
        </li>

    {% endfor %}

    </ul>

    <p>
        Total Students: {{ students|length }}
    </p>

{% else %}

    <p>No Students Available.</p>

{% endif %}

{% endblock %}

This example uses:

extends
block
if
for
forloop.counter
title
length
🧠 Template Flow
Django View
     ↓
Context Data
     ↓
Template
     ↓
Variables
     ↓
Filters / Tags
     ↓
HTML Response
     ↓
Browser
🐞 Debugging Challenges
Challenge 1

What is wrong?

{{ student.name|uppercase }}

Hint:

Is uppercase a standard Django built-in filter?

Challenge 2

What is missing?

{% for student in students %}

    {{ student.name }}
Challenge 3

What does this return if students contains 5 students?

{{ students|length }}
Challenge 4

Which is correct?

A
{{ name|upper }}
B
{% name|upper %}
🏆 Practical Task

Create a student list page.

It should display:

Student List

1. SANJANA
2. RAHUL
3. PRIYA

Total Students: 3

Requirements:

Use for
Use forloop.counter
Use upper
Use length

Also display:

No Students Available

when the list is empty.

🔥 Advanced Practice

Create:

templates/
│
├── base.html
├── navbar.html
├── footer.html
│
└── students/
    └── student_list.html

Use:

{% extends "base.html" %}

and:

{% include "navbar.html" %}

and:

{% include "footer.html" %}
🎤 Interview Questions & Answers
1. What is a Django Template Filter?

Answer:

A Template Filter modifies or transforms a variable's value before displaying it in a Django template.

Example:

{{ name|upper }}
2. What is a Template Tag?

Answer:

A Template Tag provides logic or performs an action inside a Django template.

Example:

{% if user %}
3. What is the difference between a Filter and a Template Tag?

Answer:

Filters modify values, while Template Tags provide logic or perform actions.

Example:

{{ name|upper }}

is a filter.

{% if user %}

is a template tag.

4. What does the upper filter do?

Answer:

It converts a string to uppercase.

{{ name|upper }}
5. What does the lower filter do?

Answer:

It converts a string to lowercase.

{{ name|lower }}
6. What does the title filter do?

Answer:

It converts the first character of each word to uppercase.

7. What does the length filter do?

Answer:

It returns the length of a string or the number of items in a collection.

8. What is default filter?

Answer:

It provides a default value when the original value is empty.

Example:

{{ city|default:"Unknown" }}
9. Can Django filters be chained?

Answer:

Yes. Multiple filters can be applied sequentially.

Example:

{{ name|lower|title }}
10. What is {% if %} used for?

Answer:

It is used to implement conditional logic in Django templates.

11. What is {% for %} used for?

Answer:

It is used to iterate over a collection such as a list or QuerySet.

12. What is {% include %}?

Answer:

include allows one template to reuse another template.

Example:

{% include "navbar.html" %}
13. What is {% extends %}?

Answer:

extends is used for template inheritance. It allows a child template to inherit the structure of a parent template.

Example:

{% extends "base.html" %}
14. What is {% block %}?

Answer:

A block defines a section of a parent template that child templates can override.

15. What is Template Inheritance?

Answer:

Template inheritance allows multiple templates to share a common base layout while defining their own page-specific content.

Example:

{% extends "base.html" %}
16. What is forloop.counter?

Answer:

forloop.counter provides the current iteration number starting from 1.

Example:

{% for student in students %}

    {{ forloop.counter }}. {{ student.name }}

{% endfor %}
17. Why is {% csrf_token %} used?

Answer:

It provides CSRF protection for Django forms, helping protect against Cross-Site Request Forgery attacks.

⭐ Interview Quick Revision
{{ }}
    ↓
Variables + Filters

{% %}
    ↓
Template Tags

Filter
    ↓
Modifies a value

Tag
    ↓
Logic / Action

extends
    ↓
Template inheritance

block
    ↓
Replaceable section

include
    ↓
Reusable template

for
    ↓
Loop

if
    ↓
Condition

csrf_token
    ↓
CSRF protection
📌 Important Built-in Filters
Filter	Purpose
upper	Uppercase
lower	Lowercase
title	Title case
length	Count items/characters
default	Fallback value
truncatechars	Limit characters
date	Format dates
📌 Important Template Tags
Tag	Purpose
if	Conditional logic
for	Loop
extends	Template inheritance
block	Define replaceable sections
include	Reuse templates
csrf_token	CSRF protection
🧠 Final Day 14 Summary
Template Filters
{{ variable|filter }}

Used to modify or format values.

Template Tags
{% tag %}

Used for logic and actions.

Most Important Concepts
upper
lower
title
length
default
truncatechars
date

if
for
extends
block
include
csrf_token
🚀 Day 14 Complete

Status:

 Template Filters
 Template Tags
 Filter chaining
 if
 for
 extends
 block
 include
 csrf_token
 Practical task
 Debugging challenges
 Interview questions
🔥 Next: Day 15
Django Forms + GET + POST + CSRF

Topics:

HTML Forms
GET
POST
request.GET
request.POST
CSRF
Django Forms
Form validation
is_valid()
cleaned_data
Practical Student Registration Form