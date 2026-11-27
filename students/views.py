from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def student_list(request):
    """Display all students in an HTML table."""
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})


def _handle_student_form(request, title, submit_label, success_message, student=None):
    """Process create and update student requests using a shared form template."""
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, success_message)
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    context = {
        'form': form,
        'title': title,
        'submit_label': submit_label,
        'student': student,
    }
    return render(request, 'students/student_form.html', context)


def add_student(request):
    """Create a new student record."""
    return _handle_student_form(
        request,
        title='Add student',
        submit_label='Save student',
        success_message='Student added',
    )


def update_student(request, pk):
    """Update an existing student record."""
    student = get_object_or_404(Student, pk=pk)
    return _handle_student_form(
        request,
        title='Edit student',
        submit_label='Update student',
        success_message='Student updated',
        student=student,
    )


def delete_student(request, pk):
    """Confirm and delete a student record from the database."""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, f'Removed {student.name}')
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {'student': student})
