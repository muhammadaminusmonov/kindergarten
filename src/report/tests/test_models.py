from django.test import TestCase
from django.utils import timezone

from report.models import Notification
from user.models import User


class NotificationModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create(
            username="nuriddin_98",
            password="safe_pass_456",
            first_name="Nuriddin",
            last_name="Aliyev",
            age=26,
            role=2,
            date_joined=timezone.now(),
            gender=1,
            salary=4500
        )

    def test_notification_creation(self):
        notif = Notification.objects.create(
            title="Meal Reminder",
            content="Don't forget to serve lunch by 12:00 PM.",
            notified_to=self.user
        )
        self.assertEqual(notif.title, "Meal Reminder")
        self.assertIn("lunch", notif.content.lower())
        self.assertEqual(notif.notified_to, self.user)
        self.assertTrue(isinstance(notif.notified_at, timezone.datetime))

    def test_notification_optional_content(self):
        notif = Notification.objects.create(
            title="System Alert",
            notified_to=self.user
        )
        self.assertEqual(notif.title, "System Alert")
        self.assertIsNone(notif.content)
        self.assertEqual(notif.notified_to, self.user)
