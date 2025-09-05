from django.shortcuts import render, get_object_or_404, redirect
from meal.models import Served
from django.db import transaction, models
from kids.models import Kids
from meal.models import MealIngredient
from ingredient.models import IngredientDelivered
from user.models import User
from report.models import Notification
from .froms import ServedForm
from django import forms
from view.decorators import admin_required, manager_required, cook_required, admin_or_cook_required, admin_or_manager_required


def serve(request):
    serves = Served.objects.select_related('meal', 'served_by', 'served_to').all()
    ctx = {
        'serves': serves,
    }
    return render(request, 'serve.html', ctx)

@admin_or_cook_required
def serve_detail(request, serve_id):
    serve = get_object_or_404(Served, pk=serve_id)
    original_meal = serve.meal
    original_group = serve.served_to

    # Count kids for the original serve
    original_count = serve.amount
    original_ingredients = MealIngredient.objects.filter(meal=original_meal)

    if request.method == 'POST':
        form = ServedForm(request.POST, instance=serve)
        if form.is_valid():
            with transaction.atomic():
                # STEP 1: Roll back the original ingredient usage
                for mi in original_ingredients:
                    used = mi.amount * original_count
                    deliveries = IngredientDelivered.objects.filter(
                        ingredient=mi.ingredient
                    ).order_by('delivered_at').select_for_update()

                    # We need to put “used” amount back into deliveries in reverse FIFO:
                    for delivery in reversed(list(deliveries)):
                        to_restore = min(used, mi.ingredient.amount + 0)  # ensure we don't exceed original
                        if to_restore <= 0:
                            break

                        available_space = (mi.ingredient.amount + delivery.amount) - delivery.amount
                        # allocate as much as we can back
                        restore_here = min(used, available_space)
                        delivery.amount += restore_here
                        delivery.save(update_fields=['amount'])
                        used -= restore_here

                    # Recompute Ingredient.amount
                    total_left = (
                        IngredientDelivered.objects
                        .filter(ingredient=mi.ingredient)
                        .aggregate(total=models.Sum('amount'))['total'] or 0
                    )
                    mi.ingredient.amount = total_left
                    mi.ingredient.save(update_fields=['amount'])

                # STEP 2: Save the updated Served
                updated = form.save()

                # STEP 3: Apply fresh consumption logic for the updated record
                new_group = updated.served_to
                new_count = Kids.objects.filter(group=new_group).count()
                new_ingredients = MealIngredient.objects.filter(meal=updated.meal)

                for mi in new_ingredients:
                    needed = mi.amount * new_count
                    deliveries = (
                        IngredientDelivered.objects
                        .filter(ingredient=mi.ingredient)
                        .order_by('delivered_at')
                        .select_for_update()
                    )
                    remaining = needed
                    for delivery in deliveries:
                        if remaining <= 0:
                            break
                        deduct = min(delivery.amount, remaining)
                        delivery.amount -= deduct
                        delivery.save(update_fields=['amount'])
                        remaining -= deduct

                    if remaining > 0:
                        raise forms.ValidationError(
                            f"Insufficient stock for {mi.ingredient.name}: "
                            f"needed {needed}, short by {remaining}."
                        )

                    total_left = (
                        IngredientDelivered.objects
                        .filter(ingredient=mi.ingredient)
                        .aggregate(total=models.Sum('amount'))['total'] or 0
                    )
                    mi.ingredient.amount = total_left
                    mi.ingredient.save(update_fields=['amount'])

                    # 🔔 Add Notification if total falls below threshold
                    if total_left < 100:
                        users = User.objects.filter(role__in=[3, 1])
                        for user in users:
                            Notification.objects.create(
                                title=f"Low stock alert: {mi.ingredient.name}",
                                content=f"The total amount of '{mi.ingredient.name}' has fallen below 100 (currently: {total_left}).",
                                notified_to=user
                            )

            return redirect('serve')

    else:
        form = ServedForm(instance=serve)
    ctx = {'form': form}
    return render(request, 'serve_detail.html', ctx)

@admin_or_cook_required
def serve_add(request):
    form = ServedForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            serve = form.save()

            group = serve.served_to
            kids_count = serve.amount
            meal_ingredients = MealIngredient.objects.filter(meal=serve.meal)

            for mi in meal_ingredients:
                needed = mi.amount * kids_count
                ingredient = mi.ingredient

                # Fetch delivered batches in FIFO order
                deliveries = (
                    IngredientDelivered.objects
                    .filter(ingredient=ingredient)
                    .order_by('delivered_at')
                    .select_for_update()
                )

                remaining = needed
                for delivery in deliveries:
                    if remaining <= 0:
                        break

                    if delivery.amount >= remaining:
                        delivery.amount -= remaining
                        delivery.save(update_fields=['amount'])
                        remaining = 0
                    else:
                        # consume entire batch
                        remaining -= delivery.amount
                        delivery.amount = 0
                        delivery.save(update_fields=['amount'])

                if remaining > 0:
                    # Not enough stock in deliveries
                    raise forms.ValidationError(
                        f"Insufficient stock for {ingredient.name}: "
                        f"needed {needed}, short by {remaining}."
                    )

                # After consuming deliveries, recompute the Ingredient.amount
                total_left = (
                    IngredientDelivered.objects
                    .filter(ingredient=ingredient)
                    .aggregate(total=models.Sum('amount'))
                    ['total'] or 0
                )
                ingredient.amount = total_left
                ingredient.save(update_fields=['amount'])

                # 🔔 Add Notification if total falls below threshold
                if total_left < 100:
                    users = User.objects.filter(role__in=[1, 3])
                    for user in users:
                        Notification.objects.create(
                            title=f"Low stock alert: {ingredient.name}",
                            content=f"The total amount of '{ingredient.name}' has fallen below 100 (currently: {total_left}).",
                            notified_to=user
                        ) 

        return redirect('serve')
    ctx = {
        'form': form
    }
    return render(request, 'serve_add.html', ctx)