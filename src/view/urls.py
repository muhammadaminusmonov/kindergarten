from django.urls import path, include

urlpatterns = [
    path('', include('view.login.urls')),
    path('dashboard/', include('view.dashboard.urls')),
    path('user/', include('view.user.urls')),
    path('group/', include('view.group.urls')),
    path('ingredient/', include('view.ingredient.urls')),
    path('meal/', include('view.meal.urls')),
    path('notification/', include('view.notification.urls')),
    path('serve/', include('view.serve.urls')),
]