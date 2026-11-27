from django.db import models


class Student(models.Model):
    """Represents a student record in the Student Management System."""

    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    department = models.CharField(max_length=100)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.name} ({self.department})"
