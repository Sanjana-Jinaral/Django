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

# One to One
class FoodCertificate(models.Model):
     food = models.OneToOneField(Food, on_delete=models.CASCADE, related_name="certificate")
     issue_date = models.DateTimeField()
     certificate_number = models.CharField(max_length=100)
     certificate_image = models.ImageField(upload_to='certificates/')

     def __str__(self):
        return f"Certificate for {self.food.name}"

python manage.py makemigrations
python manage.py migrate 
runserver

the problem if we go to admin panal we cannot unstand wt we r doing
Go to chai/admin.py
add-->
from django.contrib import admin
from .models import Food, FoodReview, Store, FoodCertificate

# Register your models here.
class FoodReviewInline(admin.TabularInline):
    model = FoodReview
    extra = 2

class FoodVarietyAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'price']
    inlines = [FoodReviewInline]
class StoreAdmin(admin.ModelAdmin):
    list_display = ['name', 'location']
    filter_horizontal = ('food_varieties')

class FoodCertificateAdmin(admin.ModelAdmin):
    list_display = ['food', 'certificate_number', 'issue_date']
    
admin.site.register(Food, FoodVarietyAdmin)
admin.site.register(Store, StoreAdmin)
admin.site.register(FoodCertificate, FoodCertificateAdmin)

# Error:
SystemCheckError: System check identified some issues:
ERRORS:
<class 'chai.admin.StoreAdmin'>: (admin.E018) The value of 'filter_horizontal' must be a list or tuple.


typo's bug-->(debug) filter_horizontal = ('food_varieties', )
