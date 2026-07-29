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
    filter_horizontal = ('food_varieties', ) #Many-to-Many field

class FoodCertificateAdmin(admin.ModelAdmin):
    list_display = ['food', 'certificate_number', 'issue_date']
    
admin.site.register(Food, FoodVarietyAdmin)
admin.site.register(Store, StoreAdmin)
admin.site.register(FoodCertificate, FoodCertificateAdmin)