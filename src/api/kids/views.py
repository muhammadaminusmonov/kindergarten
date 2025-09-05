from rest_framework import viewsets
from kids.models import Group, Kids
from .serializers import GroupSerializer, KidsSerializer

class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    filter_fields = ['status']

class KidsViewSet(viewsets.ModelViewSet):
    queryset = Kids.objects.all()
    serializer_class = KidsSerializer
    filter_fields = ['group', 'age']