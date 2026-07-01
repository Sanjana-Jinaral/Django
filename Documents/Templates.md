in static-->css,js
templates-->html

index.html--> i want to load and returnback
first go to views
1.Now i want to render a template.(Render means to display a template file in the browser)
2.Now i want to render a template instead of returning a simple HttpResponse. To do this, we will use the render function from django.shortcuts.

# from django.shortcuts import render
# def home(request):
#    return render(request, 'index.html')

index.html-->is a template
After running we got 'TemplateDoesNotExist'

now go to settings.py
where u will see TEMPLATES
CHANGE--> 
# 'DIRS': ['templates'],  # Specify the directory where your templates are located

now we moved index.html from templates to website
then change in views-->
# def home(request):
#  return render(request, 'website/index.html')

created css and link to html
<!-- Template Engine -->
<!-- Template engine is used to render the HTML file in the browser. The template engine allows you to create dynamic web pages by combining HTML with data from your Django application. In this case, the index.html file is being rendered as the home page of the Django app. -->
 # <link rel="stylesheet" href="{% static 'style.css' %}">

Error: TemplateSyntaxError--> did u forget to load this tag?

In Top of DOCTYPE write-->
{% load static %} -->Template engine

code is running But not applying css
so go to settings.py
at the top add-->
# import os

# STATIC_URL = 'static/'
# STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]  # Specify the directory where your static files are located





