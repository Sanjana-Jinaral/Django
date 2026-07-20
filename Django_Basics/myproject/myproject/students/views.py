from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return HttpResponse("Hello Bro! Welcome to Django Bootcamp 🚀")

def about(request):
    return HttpResponse("This is the About Page")

def contact(request):
    return HttpResponse("Contact Us")

def services(request):
    return HttpResponse("These are our services")

def student(request, id):
    return HttpResponse(f"Student ID: {id}")


def home(request):
    # context = {
    #     "name": "Sanjana",
    #     "age": 22,
    #     "city": "Bengaluru"
    # }
    context = {
    "students": ["Rahul", "Sanjana", "Amit"]
    }
    return render(request, "students/home.html", context)