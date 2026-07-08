{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Django App</title>
    <!- <link rel="stylesheet" href="../../static/style.css"> -->
    <!-- Template Engine -->
    <!-- Template engine is used to render the HTML file in the browser. The template engine allows you to create dynamic web pages by combining HTML with data from your Django application. In this case, the index.html file is being rendered as the home page of the Django app. -->
    <link rel="stylesheet" href="{% static 'style.css' %}" >
    {% comment %} <link rel="stylesheet" href="{% dynamic 'style %}"> {% endcomment %}

</head>
<body>
    <h1>Welcome to the Django App!</h1>
    <p>This is the index page.</p>
</body>
</html> 