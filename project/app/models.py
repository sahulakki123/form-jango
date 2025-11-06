from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(null=True)
    contact=models.IntegerField(null=True)
    image=models.ImageField(upload_to='file/')
    video=models.FileField(upload_to='file/')