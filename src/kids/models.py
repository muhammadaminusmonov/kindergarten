from django.db import models

class Group(models.Model):
    status_type = [
        (1, 'active'),
        (2, 'closed'),
        (3, 'completed'),
    ]
    started_at = models.DateTimeField(auto_now=True, editable=False)
    status = models.SmallIntegerField(choices=status_type, null=False, blank=False)
    name = models.CharField(max_length=20)
    kids_born_year = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return self.name

class Kids(models.Model):
    full_name = models.CharField(max_length=200)
    age = models.PositiveIntegerField(null=True, blank=True)
    dad_full_name = models.CharField(max_length=200, null=True, blank=True)
    mum_full_name = models.CharField(max_length=200, null=True, blank=True)
    dad_phone_number = models.CharField(max_length=20, null=True, blank=True)
    mum_phone_number = models.CharField(max_length=20, null=True, blank=True)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)

    def __str__(self):
        return self.full_name