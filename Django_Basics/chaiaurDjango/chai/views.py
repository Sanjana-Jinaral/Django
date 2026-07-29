from django.shortcuts import render
from .models import Food
from django.shortcuts import get_object_or_404

# Create your views here.
def all_chai(request):
    chais = Food.objects.all()
    return render(request, 'chai/all_chai.html', {'chais': chais})

def chai_detail(request, chai_id):
    chai = get_object_or_404(Food, pk=chai_id)
    return render(request, 'chai/chai_detail.html', {'chai': chai})

def chai_store_view(request):
    return render(request, 'chai/chai_store.html')
