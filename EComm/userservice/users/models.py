from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    is_seller = models.BooleanField(default=False)

    class Meta:
        db_table = 'users'   # will go into userservice_schema

class Role(models.Model):
    role = models.CharField(max_length=20)


    class Meta:
        db_table = "roles"