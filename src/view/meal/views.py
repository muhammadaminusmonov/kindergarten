from django.shortcuts import render, get_object_or_404, redirect
from meal.models import Meal, MealIngredient
from .forms import MealForm, MealIngredientForm
from view.decorators import admin_required, manager_required, cook_required, admin_or_cook_required, admin_or_manager_required
from view.refresh import refresh_ingredient_stock

def meal(request):
    refresh_ingredient_stock()
    meals = Meal.objects.all().order_by('-added_at')
    ctx = {
        "meals": meals,
    }
    return render(request, 'meal.html', ctx)

@admin_or_manager_required
def meal_detail(request, meal_id):
    refresh_ingredient_stock()
    meal = get_object_or_404(Meal, pk=meal_id)
    form = MealForm(request.POST or None, instance=meal)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('meal')
    ingredients = MealIngredient.objects.select_related('meal', 'ingredient').filter(meal=meal)
    ctx = {
        'form': form,
        'ingredients': ingredients,
    }
    return render(request, 'meal_detail.html', ctx)

@admin_or_manager_required
def meal_add(request):
    form = MealForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('meal')
    ctx = {
        'form': form
    }
    return render(request, 'meal_add.html', ctx)

@admin_or_cook_required
def meal_ingredient_add(request):
    form = MealIngredientForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('meal')
    ctx = {
        'form': form,
    }
    return render(request, 'meal_ingredient_add.html', ctx)

@admin_or_cook_required
def meal_ingredient_edit(request, ingredient_id):
    ingredient = get_object_or_404(MealIngredient, pk=ingredient_id)
    form = MealIngredientForm(request.POST or None, instance=ingredient)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('meal')
    ctx = {
        'form': form,
    }
    return render(request, 'meal_ingredient_edit.html', ctx)

@admin_or_cook_required
def meal_ingredient_delete(request, ingredient_id):
    ingredient = get_object_or_404(MealIngredient, pk=ingredient_id)
    ingredient.delete()
    return redirect('meal')