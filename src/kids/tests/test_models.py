from django.test import TestCase
from django.utils import timezone
from kids.models import Group, Kids


class GroupAndKidsModelTests(TestCase):

    def setUp(self):
        self.group = Group.objects.create(
            name="Sunflowers",
            status=1  # 'active'
        )

    def test_group_creation(self):
        self.assertEqual(self.group.name, "Sunflowers")
        self.assertEqual(self.group.status, 1)
        self.assertIsNotNone(self.group.started_at)
        self.assertTrue(isinstance(self.group.started_at, timezone.datetime))

    def test_kid_creation_with_group(self):
        kid = Kids.objects.create(
            full_name="Ali Karimov",
            dad_full_name="Karim Karimov",
            mum_full_name="Nargiza Karimova",
            dad_phone_number="998901234567",
            mum_phone_number="998901234568",
            group=self.group
        )
        self.assertEqual(kid.full_name, "Ali Karimov")
        self.assertEqual(kid.dad_full_name, "Karim Karimov")
        self.assertEqual(kid.mum_full_name, "Nargiza Karimova")
        self.assertEqual(kid.dad_phone_number, "998901234567")
        self.assertEqual(kid.group, self.group)

    def test_kid_creation_with_minimal_info(self):
        kid = Kids.objects.create(
            full_name="Laylo Rahimova",
            group=self.group
        )
        self.assertEqual(kid.full_name, "Laylo Rahimova")
        self.assertIsNone(kid.dad_full_name)
        self.assertIsNone(kid.dad_phone_number)
        self.assertEqual(kid.group, self.group)
