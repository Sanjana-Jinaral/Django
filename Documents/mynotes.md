Framework is a particular **set of rules,ideas, or beliefs** which you use in order to deal with problems or to decide what to do.

Django-->
# high-level Python web application framework
# used for rapid development
# open-source 
# works on model-view template(mvt)

Steps
Step 1: Create a Virtual Environment
python -m venv venv
venv\Scripts\activate

Step 2: Install Django
pip install django
python -m django --version #Check the installed version

Step 3: Verify Installation
pip list

Step 4: Create Your First Django Project
django-admin startproject projectname

Step 5: Open the Project
cd myproject

Step 6: Run the Development Server
python manage.py runserver

Step 7: Stop the Server
CTRL + C

Step 8:Create your first app.
python manage.py startapp students

Step 9:Open the app folder and list all the files you see.

Step 10: Create an app named
settings.py

Register it in INSTALLED_APPS
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    ...
    'students',
]

Step 11:Run the server.
python manage.py runserver

Step 12: Open students/views.py
Replace its contents with:
from django.http import HttpResponse
def home(request):
    return HttpResponse("Hello Bro! Welcome to Django Bootcamp 🚀")

Step 13: Create students/urls.py
Create a new file:
students/
    urls.py

Add:
from django.urls import path
from . import views
urlpatterns = [
    path('', views.home),
]

Step 14: Open the project's urls.py
It looks similar to:
from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]

Step 15: Run the Server
python manage.py runserver

Step 16:Create a second view:
def about(request):
    return HttpResponse("This is the About Page")

Add its URL:
/about/

Step 17:Create a third view:
def contact(request):
    return HttpResponse("Contact Us")
Add:
/contact/

Step 18:Create a fourth view:
/services/
Return:
Our Services

Step 19:Create:
/hello/<str:name>/
Example
/hello/Sanjana/

Step 20:Create:
/square/<int:number>/
Example
/square/7/

Step 21:Create:
/profile/<str:name>/<int:age>/
Output
Name : Sanjana
Age : 22

Test these URLs

Open these one by one:

http://127.0.0.1:8000/
➡️ Hello Bro! Welcome to Django Bootcamp 🚀

http://127.0.0.1:8000/about/
➡️ This is the About Page

http://127.0.0.1:8000/contact/
➡️ Contact Us

http://127.0.0.1:8000/services/
➡️ These are our services

http://127.0.0.1:8000/student/10/
➡️ Student ID: 10


