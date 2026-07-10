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

