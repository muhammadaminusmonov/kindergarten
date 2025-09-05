from django.contrib import admin
from .models import Meal, MealIngredient, Served

admin.site.register(Meal)
admin.site.register(MealIngredient)
admin.site.register(Served)