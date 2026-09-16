from django.db import models

# Create your models here.
class Users(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(max_length=2)
    email = models.EmailField()
    role = models.TextField(max_length=10)