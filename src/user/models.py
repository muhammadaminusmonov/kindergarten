from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    role_type = [
        (1, 'manager'),
        (2, 'cook'),
        (3, 'admin')
    ]
    gender_type = [
        (1, 'male'),
        (2, 'female')
    ]
    age = models.PositiveIntegerField(null=True, blank=True)
    role = models.SmallIntegerField(choices=role_type, null=True, blank=True)
    gender = models.SmallIntegerField(choices=gender_type, null=True, blank=True)
    salary = models.PositiveIntegerField(null=True, blank=True)

    USERNAME_FIELD = 'username'

    def __str__(self):
        return self.username