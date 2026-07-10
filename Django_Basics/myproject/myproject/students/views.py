from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Hello Bro! Welcome to Django Bootcamp 🚀")

def about(request):
    return HttpResponse("This is the About Page")

def contact(request):
    return HttpResponse("Contact Us")

def services(request):
    return HttpResponse("These are our services")