from django.http import HttpResponse
from django.shortcuts import render

#HTML response for the home page
def home(request):
    #return HttpResponse("Hello, welcome to my Django application! This is the home page.")
    return render(request, 'website/index.html')

def about(request):
    # return HttpResponse("This is the about page.")
    return render(request, 'website/about.html')

def contact(request):
    # return render(request, 'website/contact.html')
    return HttpResponse("This is the contact page.")

# Now i want to render a template.(Render means to display a template file in the browser)
