from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    address = models.CharField(max_length=50 , blank=True , null=True)
    age = models.PositiveBigIntegerField(blank=True , null=True)

    USERNAME_FIELD = 'username'    
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.first_name