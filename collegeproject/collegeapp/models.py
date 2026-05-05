from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    usertype=models.CharField(max_length=50)
    image=models.ImageField(upload_to='profile_images/',null=True,blank=True)

class Department(models.Model):
    dept_name=models.CharField(max_length=50)    

class Teacher(models.Model):
    Teacher_id=models.ForeignKey(User, on_delete=models.CASCADE)    
    department_id=models.ForeignKey(Department, on_delete=models.CASCADE)
    address=models.CharField(max_length=225)
    phone=models.IntegerField()

class Student(models.Model):
    student_id=models.ForeignKey(User, on_delete=models.CASCADE)
    department_id=models.ForeignKey(Department, on_delete=models.CASCADE)
    address=models.CharField(max_length=225)
    phone=models.IntegerField()