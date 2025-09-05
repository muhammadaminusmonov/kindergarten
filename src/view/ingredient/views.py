from django.shortcuts import render, redirect, get_object_or_404
from .forms import IngredientForm, IngredientDeliveredForm
from ingredient.models import Ingredient, IngredientDelivered
from view.decorators import admin_required, manager_required, cook_required, admin_or_cook_required, admin_or_manager_required
from view.refresh import refresh_ingredient_stock

@admin_or_manager_required
def ingredient(request):
    refresh_ingredient_stock()
    ingredients = Ingredient.objects.all()
    ctx = {
        'ingredients': ingredients
    }
    return render(request, 'ingredient.html', ctx)

@admin_or_manager_required
def ingredient_add(request):
    form = IngredientForm(request.POST or None)
    if form.is_valid() and request.method == 'POST':
        form.save()
        return redirect('ingredient')
    ctx = {
        'form': form
    }
    return render(request, 'ingredient_add.html', ctx)

@admin_or_manager_required
def ingredient_detail(request, ingredient_id):
    refresh_ingredient_stock()
    ingredient = get_object_or_404(Ingredient, pk=ingredient_id)
    form = IngredientForm(request.POST or None, instance=ingredient)
    if form.is_valid() and request.method == 'POST':
        form.save()
        return redirect('ingredient')
    ingredients = IngredientDelivered.objects.filter(ingredient=ingredient).order_by('-delivered_at')
    ctx = {
        'form': form,
        'ingredients': ingredients,
    }
    return render(request, 'ingredient_detail.html', ctx)

def ingredient_delivered_add(request):
    form = IngredientDeliveredForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        delivered = form.save(commit=False)
        ingredient, created = Ingredient.objects.get_or_create(
            name=delivered.name,
            defaults={'amount': 0}
        )
        ingredient.amount += delivered.amount
        ingredient.save()
        delivered.ingredient = ingredient
        delivered.save()
        return redirect('ingredient')
    ctx = {
        'form': form,
    }
    return render(request, 'ingredient_delivered_add.html', ctx)

def ingredient_delivered_edit(request, ingredient_delivered_id):
    delivered = get_object_or_404(IngredientDelivered, pk=ingredient_delivered_id)
    old_amount = delivered.amount  # Store old amount before changes

    form = IngredientDeliveredForm(request.POST or None, instance=delivered)

    if request.method == 'POST' and form.is_valid():
        delivered = form.save(commit=False)

        # Adjust Ingredient amount based on the difference
        diff = delivered.amount - old_amount
        delivered.ingredient.amount += diff
        delivered.ingredient.save()

        delivered.save()
        return redirect('ingredient')  # or wherever you want to redirect

    ctx = {'form': form}
    return render(request, 'ingredient_delivered_edit.html', ctx)

def ingredient_delivered_delete(request, ingredient_delivered_id):
    ingredient = get_object_or_404(IngredientDelivered, pk=ingredient_delivered_id)
    ingredient.delete()
    return redirect('ingredient')