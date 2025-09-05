from django.test import TestCase
from django.contrib.auth import get_user_model
User = get_user_model()


class UserModelTests(TestCase):

    def test_user_creation_with_all_fields(self):
        user = User.objects.create_user(
            username='azizbek123',
            password='testpass123',
            first_name='Azizbek',
            last_name='Toshpoʻlatov',
            age=28,
            role=1,
            gender=1,
            salary=6000
        )

        self.assertEqual(user.username, 'azizbek123')
        self.assertEqual(user.first_name, 'Azizbek')
        self.assertEqual(user.last_name, 'Toshpoʻlatov')
        self.assertEqual(user.age, 28)
        self.assertEqual(user.role, 1)
        self.assertEqual(user.gender, 1)
        self.assertEqual(user.salary, 6000)
        self.assertTrue(user.check_password('testpass123'))

    def test_user_default_str(self):
        user = User.objects.create_user(username='lola99', password='abc123')
        self.assertEqual(str(user), 'lola99')

    def test_user_with_partial_fields(self):
        user = User.objects.create_user(username='simple', password='test')
        self.assertEqual(user.username, 'simple')
        self.assertIsNone(user.age)
        self.assertIsNone(user.role)
        self.assertIsNone(user.gender)
        self.assertIsNone(user.salary)
