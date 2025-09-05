from rest_framework import viewsets
from meal.models import Meal, MealIngredient, Served
from .serializers import MealSerializer, MealIngredientSerializer, ServedSerializer

class MealViewSet(viewsets.ModelViewSet):
    queryset = Meal.objects.all()
    serializer_class = MealSerializer
    filter_fields = ['status']

class MealIngredientViewSet(viewsets.ModelViewSet):
    queryset = MealIngredient.objects.all()
    serializer_class = MealIngredientSerializer
    filter_fields = ['meal', 'ingredient']

class ServedViewSet(viewsets.ModelViewSet):
    queryset = Served.objects.all()
    serializer_class = ServedSerializer
    filter_fields = ['meal', 'served_to', 'served_by']