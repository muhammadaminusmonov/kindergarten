from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from ingredient.models import Ingredient, IngredientDelivered


class IngredientModelTests(TestCase):

    def setUp(self):
        self.delivery = IngredientDelivered.objects.create(
            name='Tomato',
            amount=100,
            expiry_date=timezone.now().date() + timedelta(days=7)
        )

    def test_ingredient_delivered_creation(self):
        self.assertEqual(self.delivery.name, 'Tomato')
        self.assertEqual(self.delivery.amount, 100)
        self.assertIsNotNone(self.delivery.delivered_at)
        self.assertTrue(self.delivery.expiry_date > timezone.now().date())

    def test_ingredient_creation_with_delivery(self):
        ingredient = Ingredient.objects.create(
            name='Tomato Paste',
            amount=20,
            delivered=self.delivery
        )
        self.assertEqual(ingredient.name, 'Tomato Paste')
        self.assertEqual(ingredient.amount, 20)
        self.assertEqual(ingredient.delivered, self.delivery)
        self.assertIsNotNone(ingredient.added_at)

    def test_ingredient_creation_without_delivery(self):
        ingredient = Ingredient.objects.create(
            name='Salt',
            amount=10
        )
        self.assertEqual(ingredient.name, 'Salt')
        self.assertEqual(ingredient.amount, 10)
        self.assertIsNone(ingredient.delivered)
        self.assertIsNotNone(ingredient.added_at)
