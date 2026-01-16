from django.db import models
from django.contrib.auth.models import AbstractUser

class AuthUserModel(AbstractUser):
    company_name=models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.username