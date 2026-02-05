from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class data(AbstractUser):
    password = models.CharField(max_length=100)
    role=models.CharField(max_length=200,default="user")
    otp=models.CharField(max_length=100,default=0)
    verified=models.CharField(max_length=100,default=False)
    islogin=models.CharField(max_length=100,default=False)
 