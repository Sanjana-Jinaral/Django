first
create views.py
then add-->

from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, welcome to my Django application! This is the home page.")

def about(request):
    return HttpResponse("This is the about page.")

def contact(request):
    return HttpResponse("This is the contact page.")


then go to urls.py
add-->
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]

then run the code
 cd Django_Basics
 cd chaiaurDjango
 ls
 python manage.py runserver
