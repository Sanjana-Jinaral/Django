new layout
chai/templates/chai_stores.html
{% extends "layout.html" %}

{% block content  %}
test content for forms
{% endblock  %}

go to views.py
def chai_store_view(request):
    return render(request, 'chai/chai_store.html')


go to urls.py