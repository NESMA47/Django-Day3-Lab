from django.db import models
from django.core.exceptions import ValidationError  

LEVEL_CHOICES = [
    ("L1", "Level 1"),
    ("L2", "Level 2"),
    ("L3", "Level 3"),
    ("L4", "Level 4"),
    ("L5", "Level 5"),
    ("L6", "Level 6"),
]

GENDER_CHOICES = [
    ("Male", "Male"),
    ("Female", "Female"),
]


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)
    hours = models.IntegerField()
    level = models.CharField(max_length=100, choices=LEVEL_CHOICES, default="L1")
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name="courses")

    def __str__(self):
        return self.name


class Student(models.Model):
    id = models.AutoField(primary_key=True) 
    phone = models.CharField(max_length=15)
    image = models.ImageField(upload_to='students/', null=True, blank=True)   
    age = models.IntegerField()
    gender = models.CharField(max_length=100, choices=GENDER_CHOICES, default="Male")
    address = models.TextField()
    level = models.CharField(max_length=100, choices=LEVEL_CHOICES, default="L1")
    
    courses = models.ManyToManyField(Course, through="Enrollment", blank=True, related_name="students")

    def __str__(self):
        return str(self.id)


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        unique_together = ("student", "course") 

    def clean(self):
        if self.student.level != self.course.level:
            raise ValidationError(f"Cannot enroll: Student level ({self.student.level}) doesn't match Course level ({self.course.level}).")
        
        if self.course.teacher is None:
            raise ValidationError(f"Cannot enroll: Course '{self.course.name}' does not have an assigned teacher yet.")

    def save(self, *args, **kwargs):
        self.full_clean()  
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.id} - {self.course.name}"