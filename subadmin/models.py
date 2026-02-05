from django.db import models
from user.models import data

# Create your models here.
class Employe(models.Model):
    Employe_id=models.BigAutoField(primary_key=True)
    employe_name=models.CharField(max_length=100)
    employe_designation=models.CharField(max_length=100)
    employe_email=models.EmailField(max_length=100,default=0)
    status=models.CharField(max_length=100)
    created_at=models.CharField(max_length=100)
    updated_at=models.CharField(max_length=100)
    govt_id=models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    image=models.ImageField(upload_to='imginsub/',blank=True,null=True)
    owner=models.ForeignKey(data,on_delete=models.CASCADE,null=True,blank=True)

class Product(models.Model):
    owner=models.ForeignKey(data,on_delete=models.CASCADE,null=True,blank=True)
    product_id=models.BigAutoField(primary_key=True)
    product_name=models.CharField(max_length=100)
    price=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    quantity = models.CharField(max_length=100)
    created_at=models.CharField(max_length=100)
    updated_at=models.CharField(max_length=100)

