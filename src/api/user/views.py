from rest_framework import viewsets
from user.models import User
from .serializers import UserSerializer
from django.contrib.auth import get_user_model
User = get_user_model()

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    filter_fields = ['role', 'gender']