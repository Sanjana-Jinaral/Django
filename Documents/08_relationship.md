django communitate to database through rapper (directly we cannot communicate)

./venv/Scripts/activate
one to many 

chai/models.py
from django.contrib.auth.models import User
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
     food_varieties = models.ManyToManyField(Food, related_name(in different table what u want be named as)="stores")
     
     def __str__(self):
        return self.name