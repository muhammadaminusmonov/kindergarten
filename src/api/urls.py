from django.urls import include, path
from rest_framework.routers import DefaultRouter
from api.user.views import UserViewSet
from api.report.views import NotificationViewSet
from api.meal.views import MealViewSet, MealIngredientViewSet, ServedViewSet
from api.kids.views import GroupViewSet, KidsViewSet
from api.ingredient.views import IngredientViewSet, IngredientDeliveredViewSet
from api.login.views import LoginView, LogoutView

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'notifications', NotificationViewSet)
router.register(r'meals', MealViewSet)
router.register(r'meal_ingredients', MealIngredientViewSet)
router.register(r'served', ServedViewSet)
router.register(r'groups', GroupViewSet)
router.register(r'kids', KidsViewSet)
router.register(r'ingredients', IngredientViewSet)
router.register(r'ingredient_deliveries', IngredientDeliveredViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('login/', LoginView.as_view(), name='api_login'),
    path('logout/', LogoutView.as_view(), name='api_logout'),
]