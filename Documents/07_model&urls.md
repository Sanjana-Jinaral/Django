model is ued for connect to database
keeps imgs in folders and urls are also saved
not complete img is in drive



if u forget admin login and pass
then we can go to script reset
# python manage.py changepassword <user_name>

to interact with database
not done in main project at production
app(chai)

chai/models.py
# Create your models here.
class Food(models.Model): #Food-->tablename
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='food_images/') #create feild(direct img donot support insead one third party plugin that is pillow)

we can directly write models in
in settings.py database
https://docs.djangoproject.com/en/5.0/ref/settings/#databases


To add date then we need to take date timezone

# Create your models here.
from django.db import models
from django.utils import timezone

class Food(models.Model): #Food-->tablename
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='food_images/') #create feild
    date_added = models.DateTimeField(default=timezone.now)


Design enum
FOOD_TYPE_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
    ]

class Food(models.Model): #Food-->tablename
    FOOD_TYPE_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
    ]
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='food_images/') #create feild
    date_added = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=20, choices=FOOD_TYPE_CHOICES)


install pillow
python -m pip install Pillow #for img

settings.py
after static
MEDIA_URLS = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


root-->urls.py

from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('chai/', include('chai.urls')), #gives complete controle over to project

    
    path("__reload__/", include("django_browser_reload.urls")),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


load changes
# python manage.py makemigrations Chai(app/model)
Migrations for 'chai':
  chai\migrations\0001_initial.py
    + Create model Food
# python manage.py migrate

with admin.py any model can be attached and seen
from .models import Food(class name)
# Register your models here.
admin.site.register(Food)

go to admin page

configer it in better way
models.py
def __str__(self):
        return self.name

app/views.py
from django.shortcuts import render
from .models import Food
# Create your views here.
def all_chai(request):
    chais = Food.objects.all()
    return render(request, 'chai/all_chai.html', {'chais': chais})


chai(app)/templates/all_chai.py
{% extends "layout.html" %}

{% block title %}
chai Page
{% endblock title %}

{% block content %}
<h1>All food for you</h1>

{% for chai in chais %}
<div class="chai-item">
<img src="{{chai.image.url}}" alt="">
<h3>{{chai.name}}</h3>
test
</div>
{% endfor  %}

{% endblock %}


http://127.0.0.1:8000/chai/

as per ur styling
{% extends "layout.html" %}

{% block title %}
chai Page
{% endblock title %}

{% block content %}
<h1>All food for you</h1>

<div class="grid grid-cols-3 gap-4 m-4">

{% for chai in chais %}
<div class="bg-yellow-500 p-5 rounded">
<img class="rounded shadow-lg" src="{{chai.image.url}}" alt="">
<h3 class="text-xl font-bold">{{chai.name}}</h3>
<a href="#">
<button
type="button"
class="inline-flex items-center w-[100%] block justify-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-orange-600 hover:bg-orange-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-orange-500"
>
{{chai.type}} - {{chai.id}}
</button></a>
</div>
{% endfor  %}
</div>

{% endblock %}

add description
go to models.py
... from django.shortcuts import get_object_or_404
....
description = models.TextField(default='') 
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)


views.py
def chai_detail(request, chai_id):
    chai = get_object_or_404(Food, pk=chai_id)
    return render(request, 'chai/chai_detail.html', {'chai': chai})

urls.py
path('<int:chai_id>/', views.chai_detail, name='chai_detail'),

go to all_chai.html
<a href="{% url 'chai_detail' chai.id %}"> chai_detail---> url_name

