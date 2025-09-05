from django.urls import path
from .views import group, group_add, group_detail, kid_add, kid_detail, kid_delete

urlpatterns = [
    path('', group, name='group'),
    path('add/', group_add, name='group_add'),
    path('<int:group_id>/', group_detail, name='group_detail'),
    path('kid/', kid_add, name='kid_add'),
    path('kid/<int:kid_id>/', kid_detail, name='kid_edit'),
    path('kid/delete/<int:kid_id>/', kid_delete, name='kid_delete'),
]