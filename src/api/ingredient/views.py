from rest_framework import viewsets
from ingredient.models import Ingredient, IngredientDelivered
from .serializers import IngredientSerializer, IngredientDeliveredSerializer

class IngredientViewSet(viewsets.ModelViewSet):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer
    filter_fields = ['name']

class IngredientDeliveredViewSet(viewsets.ModelViewSet):
    queryset = IngredientDelivered.objects.all()
    serializer_class = IngredientDeliveredSerializer
    filter_fields = ['ingredient', 'expiry_date']