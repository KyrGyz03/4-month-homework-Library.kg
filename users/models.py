from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class CustomUser(User):
    phone_number = models.CharField(max_length=20)
    photo = models.ImageField(upload_to='users/')

    GENDER = (
        ('М', 'М'),
        ('Ж', 'Ж'),
        ('Другое', 'Другое'),
    )
    gender = models.CharField(max_length=20, choices=GENDER)
    experience = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.username