from django.urls import path
from view.serve.views import serve, serve_detail, serve_add

urlpatterns = [
    path('', serve, name='serve'),
    path('add/', serve_add, name='serve_add'),
    path('<int:serve_id>/', serve_detail, name='serve_detail'),
]