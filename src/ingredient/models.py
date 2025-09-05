from django.db import models

class Ingredient(models.Model):
    name = models.CharField(max_length=200)
    amount = models.PositiveIntegerField(null=False, blank=False, default=0)
    added_at = models.DateTimeField(auto_now_add=True, auto_now=False, editable=False)
    updated_at = models.DateTimeField(auto_now=True, editable=False)

    def __str__(self):
        return self.name

class IngredientDelivered(models.Model):
    name = models.CharField(max_length=200)
    amount = models.PositiveIntegerField(null=False, blank=False)
    delivered_at = models.DateTimeField(auto_now=True, editable=False)
    expiry_date = models.DateField(null=False, blank=False)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE, related_name='deliveries')

    def __str__(self):
        return self.name