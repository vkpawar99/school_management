from django.db import models
from core.models import BaseModel


# Create your models here.
class School( BaseModel):
    name = models.CharField(max_length=50 , null=False )
    address = models.CharField(null=True, blank=True)
    contact = models.CharField(max_length=12,null=True, blank=True)
    City = models.CharField(max_length=15,null= True)


class AcademicYear( BaseModel):
    name = models.CharField(max_length=10 , null= False )
    school = models.ForeignKey(School , on_delete=models.DO_NOTHING)
    is_active = models.BooleanField(null=False , default=True)
    start_date = models.DateField(null= True)
    end_date = models.DateField(null=True, blank=True)

class OrganizationBase(models.Model):
    school = models.ForeignKey(School , on_delete= models.CASCADE , related_name="%(class)s_school")
    academic_year = models.ForeignKey(AcademicYear , on_delete=models.CASCADE , related_name="%(class)s_academic_year")   
    class Meta:
        abstract=True


class SchoolClass( BaseModel, OrganizationBase):
    name = models.CharField(max_length=15 , null= False)
    section = models.CharField(max_length=1 ,default='A')    
    class_teacher = models.ForeignKey('accounts.TeacherProfile' , on_delete=models.SET_NULL ,null=True)
    # class_teacher = 
    class Meta:
        unique_together = ['name' , 'section']


class Subject( BaseModel , OrganizationBase):
    name = models.CharField(max_length=15 ,null= False )



class StudentAcademic(BaseModel , OrganizationBase):
    student = models.ForeignKey('accounts.StudentProfile' , on_delete=models.CASCADE ,related_name='student_profile')
    class_section = models.ForeignKey(SchoolClass , on_delete= models.CASCADE)
    roll_number = models.CharField(max_length=50,null=True)
    
    
class TeacherAcademic( BaseModel , OrganizationBase):
    teacher = models.ForeignKey('accounts.TeacherProfile' , on_delete=models.CASCADE ,related_name='teacher_profile') 
    class_teacher = models.BooleanField(default=False)
    






