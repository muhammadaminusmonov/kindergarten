from django.db import models
from user.models import User

class Notification(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField(null=True, blank=True,)
    notified_at = models.DateTimeField(auto_now=True, editable=False)
    notified_to = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    @classmethod
    def notify_once_per_day(cls, user, title, content=None):
        now = timezone.now()
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)

        exists = cls.objects.filter(
            title=title,
            content=content,
            notified_to=user,
            notified_at__gte=start_of_day
        ).exists()

        if not exists:
            return cls.objects.create(
                title=title,
                content=content,
                notified_to=user
            )
        return None