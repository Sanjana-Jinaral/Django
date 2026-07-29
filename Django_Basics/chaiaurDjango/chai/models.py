from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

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


# One to Many
class FoodReview(models.Model):
     foods=models.ForeignKey(Food, on_delete=models.CASCADE, related_name="reviews")
     user = models.ForeignKey(User, on_delete=models.CASCADE)
     rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
     comment = models.TextField()
     date_added = models.DateTimeField(default=timezone.now)

     def __str__(self):
        return f"{self.user.username} - {self.foods.name}"


# Many to Many
class Store(models.Model):
     name = models.CharField(max_length=100)
     location = models.CharField(max_length=200)
     food_varieties = models.ManyToManyField(Food, related_name="stores")
     
     def __str__(self):
        return self.name

# One to One
class FoodCertificate(models.Model):
     food = models.OneToOneField(Food, on_delete=models.CASCADE, related_name="certificate")
     issue_date = models.DateTimeField()
     certificate_number = models.CharField(max_length=100)
     certificate_image = models.ImageField(upload_to='certificates/')

     def __str__(self):
        return f"Certificate for {self.food.name}"
