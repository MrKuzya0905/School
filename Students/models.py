from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator, ValidationError


phone_validator = RegexValidator(
    regex=r'^\+380\d{9}$',
    message="Телефон має бути у форматі +380XXXXXXXXX"
)


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(12), MaxValueValidator(18)]
    )
    phone = models.CharField(max_length=13, validators=[phone_validator])

    def str(self):
        return self.user.username


class Course(models.Model):
    name = models.CharField(max_length=100)

    def str(self):
        return self.name


class StudentCourse(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    priority = models.PositiveIntegerField()

    class Meta:
        unique_together = ('student', 'course')

