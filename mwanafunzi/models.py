from django.db import models
from django.utils.text import slugify

# Create your models here.
class Parent (models.Model):
    father_name = models.CharField(max_length=100, null=True, blank=True)
    father_occupation = models.CharField(max_length=100, null=True, blank=True)
    father_mobile = models.CharField(max_length=100, null=True, blank=True)
    #father_email = models.EmailField(max_length=100)
    mother_name = models.CharField(max_length=100, null=True, blank=True)
    mother_occupation = models.CharField(max_length=100, null=True, blank=True)
    mother_mobile = models.CharField(max_length=100, null=True, blank=True)
    # mother_email = models.EmailField(max_length=100)
    guardian_name = models.CharField(max_length=100, null=True, blank=True)
    guardian_occupation = models.CharField(max_length=100, null=True, blank=True)
    guardian_mobile = models.CharField(max_length=100, null=True, blank=True)
    # guardian_email = models.EmailField(max_length=100)
    # present_address = models.TextField()
    current_address = models.TextField(null=True, blank=True)
    
    def __str__(self) ->str:
        return f"{self.father_name} & {self.mother_name}"
    
class Student (models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female')])
    # date_of_birth = models.DateField()
    student_class = models.CharField(max_length=100, null=True, blank=True)
    religion = models.CharField(max_length=100, null=True, blank=True)
    joining_date = models.DateField(null=True, blank=True)
    mobile_number = models.CharField(max_length=15, null=True, blank=True)
    admission_number = models.CharField(max_length=15, null=True, blank=True)
    # section = models.CharField(max_length=15)
    student_image = models.ImageField(upload_to='student/', blank = True)
    parents = models.OneToOneField(Parent, on_delete=models.CASCADE)
    slug = models.SlugField(max_length=255, blank = True)
    
    
    def save (self, *args, **kwargs):
        if not self.slug:
            self.slug =slugify(f"{self.first_name}-{self.last_name}-{self.student_id}")
        super(Student, self).save(*args, **kwargs)
        
    def __str__(self):
        return f"{self.first_name} {self.last_name} {self.student_id}"