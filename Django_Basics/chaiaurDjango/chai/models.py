from django.db import models
from django.utils import timezone

# Create your models here.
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
    description = models.TextField(default='') 
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

def __str__(self):
        return self.name