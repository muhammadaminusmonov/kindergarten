from django.test import TestCase
from django.utils import timezone
from meal.models import Meal, MealIngredient, Served
from ingredient.models import Ingredient
from user.models import User
from kids.models import Group


class MealModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create(
            username="server01",
            password="securepassword123",
            first_name="Ali",
            last_name="Aliyev",
            age=30,
            role=1,
            date_joined=timezone.now(),
            gender=1,
            salary=5000
        )

        self.group = Group.objects.create(
            name="Roses",
            status=1
        )

        self.ingredient = Ingredient.objects.create(
            name="Carrot",
            amount=50
        )

        self.meal = Meal.objects.create(
            name="Carrot Soup",
            description="Healthy carrot soup for kids",
            status=1
        )

    def test_meal_creation(self):
        self.assertEqual(self.meal.name, "Carrot Soup")
        self.assertEqual(self.meal.status, 1)
        self.assertTrue(isinstance(self.meal.added_at, timezone.datetime))
        self.assertIn("carrot", self.meal.description.lower())

    def test_meal_ingredient_creation(self):
        meal_ingredient = MealIngredient.objects.create(
            meal=self.meal,
            ingredient=self.ingredient,
            amount=20
        )
        self.assertEqual(meal_ingredient.meal, self.meal)
        self.assertEqual(meal_ingredient.ingredient, self.ingredient)
        self.assertEqual(meal_ingredient.amount, 20)

    def test_served_creation(self):
        served = Served.objects.create(
            meal=self.meal,
            served_by=self.user,
            served_to=self.group,
            status=1
        )
        self.assertEqual(served.meal, self.meal)
        self.assertEqual(served.served_by, self.user)
        self.assertEqual(served.served_to, self.group)
        self.assertEqual(served.status, 1)
        self.assertTrue(isinstance(served.served_at, timezone.datetime))
