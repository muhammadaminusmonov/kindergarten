from django.db import models
from ingredient.models import Ingredient
from user.models import User
from kids.models import Group

class Meal(models.Model):
    status_type = [
        (1, 'active'),
        (2, 'inactive'),
    ]
    name = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    added_at = models.DateTimeField(auto_now=True, editable=False)
    status = models.SmallIntegerField(choices=status_type, null=False, blank=False, default=1)

    def __str__(self):
        return self.name

class MealIngredient(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField(null=False, blank=False)

    def __str__(self):
        return self.ingredient.name

class Served(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    served_by = models.ForeignKey(User, on_delete=models.CASCADE)
    served_to = models.ForeignKey(Group, on_delete=models.CASCADE)
    served_at = models.DateTimeField(auto_now=True, editable=False)
    amount = models.PositiveIntegerField(null=False, blank=False, default=20)

    def __str__(self):
        return self.meal.name