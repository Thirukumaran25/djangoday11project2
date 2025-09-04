from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.

class User(AbstractUser):
    USER_ROLES = (
        ('student', 'Student'),
        ('instructor', 'Instructor'),
    )
    role = models.CharField(max_length=10, choices=USER_ROLES, default='student')

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, related_name='student_profile')
    bio = models.TextField(blank=True)
    enrolled_courses = models.ManyToManyField('Course', blank=True, related_name='students')
    progress_data = models.JSONField(default=dict) # To store progress data, e.g., {'course_id': 'completed'}

    def __str__(self):
        return self.user.username

class InstructorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, related_name='instructor_profile')
    bio = models.TextField(blank=True)
    specialization = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username

class Course(models.Model):
    title = models.CharField(max_length=200)
    instructor = models.ForeignKey(InstructorProfile, on_delete=models.CASCADE, related_name='courses')
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title