from django.urls import path
from .views import (
    ingredient,
    ingredient_add,
    ingredient_detail,
    ingredient_delivered_add,
    ingredient_delivered_edit,
    ingredient_delivered_delete
)

urlpatterns = [
    path('', ingredient, name='ingredient'),
    path('add/', ingredient_add, name='ingredient_add'),
    path('<int:ingredient_id>/', ingredient_detail, name='ingredient_detail'),
    path('delivered/', ingredient_delivered_add, name='ingredient_deliver_add'),
    path('delivered/<int:ingredient_delivered_id>', ingredient_delivered_edit, name='ingredient_deliver_edit'),
    path('delivered/delete/<int:ingredient_delivered_id>/', ingredient_delivered_delete, name='ingredient_deliver_delete'),
]