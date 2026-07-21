https://pypi.org/project/django-tailwind/

To install Tailwind in Django
pip install django-tailwind
pip install 'django-tailwind[reload]'

From uv to back to pip
python -m ensurepip --upgrade
or 
python -m pip install --upgrade

Go to chaiaurDjango(main)-->settings.py
INSTALLED_APPS = [
    ....
    'django.contrib.staticfiles',
    'chai', 
    'tailwind'   
]

python manage.py tailwind init(to start tailwind they give tailwind init)
Enter Tailwind app name [theme]: Enter
INSTALLED_APPS = [
    ....
    'django.contrib.staticfiles',
    'chai', 
    'tailwind',
    'theme'
]

TAILWIND_APP_NAME= 'theme'
INTERNAL_IPS=['127.0.0.1'] --> TO RUN 2 PORTS AT A TIME/ IF DOMAIN IS MAP U CAN THAT ALSO

INSTALL/initialize theme(tailwind) APP
python manage.py tailwind install


theme-->templates-->base.html
they have there layout/base
{% load static tailwind_tags %}
...
if u want to injuct tailwind then u can because of line no 1 and 9
as we already have base template we will add in it

run the server to check the work complated

python manage.py runserver 

we can add tailwind in layout but y not index 
add class 
<h1 class="bg-orange-500 text-3xl">Hello World! | Home Page</h1>

to start continuesly tailwind continuesly building css
python manage.py tailwind start for product replace start with build (we get producion grade)


Go to Settings add a path
NPM_BIN_PATH=''--> u have search npm 
for that open command prompt --> where npm
E:\New Folder\npm.cmd

NPM_BIN_PATH = r"E:\New Folder\npm.cmd" r" are because of problems in /

pip install django-browser-reload

then add INSTALLED_APPS=[...,
'django_browser_reload']
TO RELOAD AUTOMATICALLY

MIDDLEWARE=[.....,
"django_browser_reload.middleware.BrowserReloadMiddleware",
]

Go to main_project-->urls.py
path("__reload__/", include("django_browser_reload.urls")), --> show be at last because it sends gzip which is heay path

admin templates of tailwind is easy to implement --->just inject with some setting change(admin revam) 
highly costavantable, talk directly to model



### CORE ERROR: 18 unapplied migration(s) 
we cannot directly talk mysql or database instade django ORM communicate 2 main commands

python manage.py migrate

url\admin

To create superuser
python manage.py createsuperuser
Username (leave blank to use 'victus'):  
Email address: 
Password: sanjana@123
Password (again):sanjana@123
