from django.utils import timezone
from django.db.models import Sum
from ingredient.models import Ingredient, IngredientDelivered
from user.models import User
from report.models import Notification
from meal.models import Served
from django.db.models import Count
from django.db.models.functions import TruncMonth

def refresh_ingredient_stock():
    today = timezone.now().date()

    IngredientDelivered.objects.filter(
        expiry_date__lt=today,
        amount__gt=0
    ).update(amount=0)

    for ingredient in Ingredient.objects.all():
        total = ingredient.deliveries.filter(
            expiry_date__gte=today
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        ingredient.amount = total
        ingredient.save()

        if total < 100:
            users = User.objects.filter(role__in=[1, 3])
            for user in users:
                Notification.objects.create(
                    title=f"Low stock alert: {ingredient.name}",
                    content=f"The total amount of '{ingredient.name}' has fallen below 100 (currently: {total}).",
                    notified_to=user
                )

    current_month_start = today.replace(day=1)
    prev_month_end = current_month_start - timezone.timedelta(days=1)
    prev_month_start = prev_month_end.replace(day=1)

    # Aggregate servings count per month
    servings_by_month = Served.objects.annotate(month=TruncMonth('served_at')) \
        .values('month') \
        .annotate(count=Count('id')) \
        .order_by('month')

    # Extract counts for previous and current month
    prev_month_count = 0
    current_month_count = 0

    for record in servings_by_month:
        month = record['month'].date()
        if month == prev_month_start:
            prev_month_count = record['count']
        elif month == current_month_start:
            current_month_count = record['count']

    # Avoid division by zero
    if prev_month_count == 0:
        return

    increase_percentage = ((current_month_count - prev_month_count) / prev_month_count) * 100

    if increase_percentage >= 15:
        users = User.objects.filter(role__in=[1, 3])
        for user in users:
            Notification.objects.create(
                title=f"Serving Increase Alert",
                content=(
                    f"Servings increased by {increase_percentage:.1f}% in {current_month_start.strftime('%B %Y')} "
                    f"compared to {prev_month_start.strftime('%B %Y')}."
                ),
                notified_to=user
            )