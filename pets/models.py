from django.db import models
from django.contrib.auth.models import User 

class Pet(models.Model):
    age=models.IntegerField()
    gender=models.CharField(max_length=10)
    breed=models.CharField(max_length=100)
    category=models.CharField(max_length=10, choices=[('Dog','Dog'),('Cat','Cat'),('Bird','Bird'),('Other','Other')])
    pet_image=models.ImageField(upload_to='pet_images/')
    description=models.TextField()
    added_by=models.ForeignKey(User,on_delete=models.CASCADE)
   

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Adopted', 'Adopted'),
        ('Under Treatment', 'Under Treatment'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Available')
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pin_code = models.CharField(max_length=10)