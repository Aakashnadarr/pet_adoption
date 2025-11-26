from django.db import models

class User(models.Model):
    username=models.CharField(max_length=150, unique=True)
    email=models.EmailField(unique=True)
    number=models.CharField(max_length=10, unique=True)
    password=models.CharField(max_length=128)

    def __str__(self):
        return self.username

class Address(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    pin_code=models.IntegerField()
    address=models.TextField()
    
    def __str__(self):
        return f"{self.user.username} - {self.city}"