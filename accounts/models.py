from django.db import models
from django.contrib.auth.models import AbstractUser
from core.models import BaseModel
# Create your models here.

class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('teacher', 'Teacher'),
    )

    role = models.CharField(max_length=15,choices=ROLE_CHOICES , null=False)
    created_at = models.DateTimeField(auto_now_add=True,null=False)


class Gender_Choice(models.TextChoices):
    MALE = 'male' , 'Male'
    FEMALE = 'female' , 'Female'

class StudentProfile(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    dob     = models.DateField(null=True)
    gender = models.CharField(max_length=6,choices=Gender_Choice.choices ,null=False , default=Gender_Choice.MALE)
    address = models.CharField(max_length=100 , null=True)
    parent_contact = models.CharField(max_length=12,null=True) 
    father_name = models.CharField(max_length=50,null=True) 
    mother_name = models.CharField(max_length=50,null=True) 

class TeacherProfile(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    dob     = models.DateField(null=True)
    gender = models.CharField(max_length=6,choices=Gender_Choice.choices ,null=False , default=Gender_Choice.MALE)
    address = models.CharField(max_length=100 , null=True)
    contact = models.CharField(max_length=12,null=True) 
    subjects = models.ManyToManyField('organization.Subject' , related_name='subject_skills' , blank= True)
    
