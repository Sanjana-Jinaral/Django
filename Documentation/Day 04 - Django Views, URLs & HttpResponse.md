# Day 04 - Django Views, URLs & HttpResponse

> **Course:** Django Bootcamp
> **Day:** 04
> **Topic:** Views, URLs & HttpResponse

---

# 🎯 Learning Objectives

* Understand Django Views.
* Learn what URLs are.
* Understand the Request-Response Cycle.
* Learn about HttpResponse.
* Connect URLs to Views.
* Display your first web page.

---

# 📘 What is a View?

## Definition (Interview)

A **View** is a Python function or class that receives an HTTP request, processes it, and returns an HTTP response.

## Simple Definition

A View decides **what the user should see**.

Example:

```
User visits Homepage

↓

View executes

↓

Response is sent to Browser
```
## Real-Lifr Example
Imagine you're in a restaurant.

👤 Customer = Browser
🧾 Order = Request
👨‍🍳 Chef = View
🍕 Food = Response

The chef receives the order, prepares it, and sends it back.

Similarly, a View receives the request, processes it, and returns a response.


---

# 📘 What is a URL?

## Definition

A **URL (Uniform Resource Locator)** is the address used to access a web page or resource.

Examples

```
/
/about/
/contact/
/services/
```

---

# 📘 What is HttpResponse?

## Definition

`HttpResponse` is a Django class used to send data from the server to the browser.

Example

```python
from django.http import HttpResponse #Imports the class that sends data back to the browser.

def home(request): #request contains information about the incoming HTTP request.
    return HttpResponse("Hello Django") #Sends a response back to the browser.
```

---

# 📘 Request → Response Cycle(How Does Django Handle a Request?)

```
Browser

↓

Request

↓

Project urls.py

↓

App urls.py

↓

View

↓

HttpResponse

↓

Browser
```

---

# 📘 Why do we use include()?

`include()` connects the Project URL configuration with an App URL configuration.

Example

```python
path('', include('students.urls')) # For requests to the root URL, check the URLs defined in the students app.
```

This keeps the project modular and organized.

---

# 📘 Function-Based View (FBV)

Example

```python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Django")
```

---

# 📘 URL Mapping

students/urls.py

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
]
```

Project urls.py

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]
```

---

# 📘 Quick Revision

* View = Business Logic
* URL = Web Address
* HttpResponse = Sends response to browser
* request = Information sent by browser
* include() = Connects project URLs with app URLs

---

# 🐞 Debugging Notes

## 1. Forgot to import HttpResponse

```python
def home(request):
    return HttpResponse("Hello")
```

### Error

```
NameError:
name 'HttpResponse' is not defined
```

### Reason

Python does not know what `HttpResponse` is because it was not imported.

---

## 2. Forgot return

```python
from django.http import HttpResponse

def home(request):
    HttpResponse("Hello")
```

### Error

```
The view didn't return an HttpResponse object.
It returned None instead.
```

### Reason

The view creates an HttpResponse object but never returns it.

---

## 3. Forgot include()

```
path('', include('students.urls'))
```

### Result

The browser will show **404 Page Not Found** because Django cannot find a matching URL pattern.

---

# 🎤 Interview Questions & Answers

## 1. What is a View?

**Answer:**

A View is a Python function or class that receives an HTTP request, processes it, and returns an HTTP response.

---

## 2. What is HttpResponse?

**Answer:**

HttpResponse is a Django class used to send data from the server to the browser.

---

## 3. What is a URL?

**Answer:**

A URL (Uniform Resource Locator) is the web address used to access a resource.

---

## 4. Which file contains business logic?

**Answer:**

`views.py`

---

## 5. Which file maps URLs to Views?

**Answer:**

`urls.py`

---

## 6. Why do we use include()?

**Answer:**

`include()` connects the project's URL configuration with an app's URL configuration, making the project modular and easier to maintain.

---

## 7. What is request in Django?

**Answer:**

`request` is an object that contains all information sent by the client, such as request method, URL, headers, cookies, session data, and form data.

---

## 8. What happens if a View does not return HttpResponse?

**Answer:**

Django raises an error because every view must return an HttpResponse (or another valid response object).

---

## 9. What happens if HttpResponse is not imported?

**Answer:**

Python raises a **NameError** because it cannot recognize `HttpResponse`.

---

## 10. Explain the Django Request-Response Cycle.

**Answer:**

1. Browser sends a request.
2. Django receives the request.
3. `urls.py` matches the URL.
4. The corresponding View is executed.
5. The View returns an HttpResponse.
6. Django sends the response back to the browser.

---

# 💻 Practical Tasks

✅ Create Home Page

✅ Create About Page

✅ Create Contact Page

✅ Create Services Page

✅ Connect URLs

✅ Run the Django Development Server

---

# 📝 Homework

1. Create four views:

   * Home
   * About
   * Contact
   * Services

2. Map each view to a URL.

3. Run the server and verify each page.

4. Practice answering all interview questions without looking at the notes.

---

# ⭐ Quick Cheat Sheet

| Topic        | Remember                          |
| ------------ | --------------------------------- |
| View         | Business Logic                    |
| URL          | Web Address                       |
| HttpResponse | Sends response to browser         |
| request      | Client request object             |
| include()    | Connects Project URLs to App URLs |
| views.py     | Stores Views                      |
| urls.py      | Maps URLs                         |

---

# 🚀 Day 04 Summary

* Learned Django Views.
* Learned URL Mapping.
* Understood HttpResponse.
* Connected URLs with Views.
* Built the first web pages.
* Learned common debugging scenarios.
* Practiced interview questions.

---

## ✅ Day 04 Status

**Completed ✔️**


## Paratical Coding
Step 1: Open students/views.py

Replace its contents with:

from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Bro! Welcome to Django Bootcamp 🚀")



Step 2: Create students/urls.py

Create a new file:

students/
    urls.py

Add:

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
]



Step 3: Open the project's urls.py

It looks similar to:

from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

Update it to:

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]


Step 4: Run the Server
python manage.py runserver