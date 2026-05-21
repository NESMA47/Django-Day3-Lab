from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Course(models.Model):
    LEVEL_CHOICES = [(f'L{i}', f'Level {i}') for i in range(1, 7)]
    name = models.CharField(max_length=100)
    hours = models.IntegerField()
    level = models.CharField(max_length=2, choices=LEVEL_CHOICES)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='courses')

    def __str__(self):
        return self.name

class Student(models.Model):
    GENDER_CHOICES = [('Male', 'Male'), ('Female', 'Female')]
    LEVEL_CHOICES = [(f'L{i}', f'Level {i}') for i in range(1, 7)]
    
    phone = models.CharField(max_length=20)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    address = models.TextField()
    level = models.CharField(max_length=2, choices=LEVEL_CHOICES)
    image = models.ImageField(upload_to='students/', null=True, blank=True)

    def __str__(self):
        return f"Student {self.id}"

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        unique_together = ('student', 'course')