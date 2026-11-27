from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """Admin configuration for managing Student entries."""

    list_display = ('id', 'name', 'email', 'age', 'department')
    search_fields = ('name', 'email', 'department')
