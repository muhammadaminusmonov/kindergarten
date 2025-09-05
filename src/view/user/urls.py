from django.urls import path
from .views import user, user_add, user_edit, user_delete

urlpatterns = [
    path('', user, name='user'),
    path('add/', user_add, name='user_add'),
    path('eidt/<int:user_id>/', user_edit, name='user_edit'),
    path('delete/<int:user_id>/', user_delete, name='user_delete'),
]