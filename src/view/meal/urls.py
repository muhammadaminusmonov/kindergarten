from django.urls import path
from .views import meal, meal_add, meal_detail, meal_ingredient_add, meal_ingredient_edit, meal_ingredient_delete

urlpatterns = [
    path('', meal, name='meal'),
    path('add/', meal_add, name='meal_add'),
    path('<int:meal_id>/', meal_detail, name='meal_detail'),
    path('ingredient/add/', meal_ingredient_add, name='meal_ingredient_add'),
    path('ingredient/<int:ingredient_id>', meal_ingredient_edit, name='meal_ingredient_edit'),
    path('ingredient/delete/<int:ingredient_id>', meal_ingredient_delete, name='meal_ingredient_delete'),
]