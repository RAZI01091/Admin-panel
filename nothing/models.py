from django.db import models

# Create your models here.

class table(models.Model):
    username=models.CharField(max_length=10)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=8)
    is_active=models.BooleanField(null=True)

    










