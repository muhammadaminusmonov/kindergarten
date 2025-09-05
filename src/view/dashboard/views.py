from django.shortcuts import render
from meal.models import Meal, MealIngredient, Served
from ingredient.models import Ingredient, IngredientDelivered
from django.db import models
from django.utils import timezone
from view.refresh import refresh_ingredient_stock
from collections import defaultdict

def dashboard(request):
    refresh_ingredient_stock()
    meals = Meal.objects.all()
    for meal in meals:
        meal_ingredients = MealIngredient.objects.filter(meal=meal)
        portion_counts = []

        for mi in meal_ingredients:
            ingredient = mi.ingredient
            required_amount = mi.amount

            if required_amount == 0:
                continue

            total_available = IngredientDelivered.objects.filter(
                ingredient=ingredient,
                expiry_date__gte = timezone.now().date()
            ).aggregate(models.Sum('amount'))['amount__sum'] or 0

            possible_portions = total_available // required_amount
            portion_counts.append(possible_portions)

        # Set max portions if ingredients exist, otherwise 0
        meal.max_meal_portion_can_be_made = min(portion_counts) if portion_counts else 0

    deliveries = IngredientDelivered.objects.all()
    delivered_by_month = defaultdict(int)
    for d in deliveries:
        month = d.delivered_at.strftime('%Y-%m')
        delivered_by_month[month] += d.amount

    # --- Ingredient Served Monthly ---
    served_by_month = defaultdict(int)
    servings = Served.objects.select_related('meal').all()
    for s in servings:
        month = s.served_at.strftime('%Y-%m')
        ingredients = MealIngredient.objects.filter(meal=s.meal)
        for ing in ingredients:
            served_by_month[month] += ing.amount

    delivered_months = sorted(delivered_by_month.keys())
    served_months = sorted(served_by_month.keys())

    delivered_amounts = [delivered_by_month[m] for m in delivered_months]
    served_amounts = [served_by_month[m] for m in served_months]

    ctx = {
        'meals': meals,
        'delivered_months': delivered_months,
        'served_months': served_months,
        'delivered_amounts': delivered_amounts,
        'served_amounts': served_amounts,
    }
    return render(request, 'dashboard.html', ctx)