print("USING THIS MODEL FILE:", __file__)
from django.db import models

# Create your models here.

class RegisterForm(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    place=models.CharField(max_length=100)
    dob=models.DateField()
    email=models.EmailField()
    password=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
############ Todo ##############
class ToDo(models.Model):
    note=models.CharField(max_length=100)
    completed=models.BooleanField(default=False)
    created=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.note
    
