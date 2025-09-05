from rest_framework import serializers
from meal.models import Meal, MealIngredient, Served

class MealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meal
        fields = '__all__'

class MealIngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealIngredient
        fields = '__all__'

class ServedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Served
        fields = '__all__'