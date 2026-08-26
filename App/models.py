from django.db import models

# Student Model.
class Student(models.Model):
    name = models.CharField(max_length=50)
    age = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    department = models.CharField(max_length=50)
    
    def __str__(self):
        return f"student {name} added sucessfully"