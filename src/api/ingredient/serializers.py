from rest_framework import serializers
from ingredient.models import Ingredient, IngredientDelivered

class IngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = '__all__'

class IngredientDeliveredSerializer(serializers.ModelSerializer):
    class Meta:
        model = IngredientDelivered
        fields = '__all__'