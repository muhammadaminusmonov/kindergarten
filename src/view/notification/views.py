from django.shortcuts import render
from report.models import Notification
from view.refresh import refresh_ingredient_stock
from django.http import JsonResponse

def notification(request):
    refresh_ingredient_stock()
    notifications = Notification.objects.all().order_by('-notified_at')
    # ctx = {
    #         'notifications': notifications,
    #     }
    # return render(request, 'notification.html', ctx)
    return JsonResponse({
        "notifications": notifications,
    }, status=200)