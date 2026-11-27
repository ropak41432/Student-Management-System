from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def student_list(request):
    """Display all students in an HTML table."""
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})


def _handle_student_form(request, title, submit_label, build_success_message, student=None):
    """Process create and update student requests using a shared form template."""
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            saved_student = form.save()
            messages.success(request, build_success_message(saved_student))
            return redirect('student_list')
        messages.error(request, 'Could not save student details. Fix the highlighted fields below.')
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
        build_success_message=lambda s: f'Added "{s.name}" to Student Management System',
    )


def update_student(request, pk):
    """Update an existing student record."""
    student = get_object_or_404(Student, pk=pk)
    return _handle_student_form(
        request,
        title='Edit student',
        submit_label='Update student',
        build_success_message=lambda s: f'Updated details for "{s.name}"',
        student=student,
    )


def delete_student(request, pk):
    """Confirm and delete a student record from the database."""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        name = student.name
        student.delete()
        messages.success(request, f'Deleted "{name}" from Student Management System')
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {'student': student})
