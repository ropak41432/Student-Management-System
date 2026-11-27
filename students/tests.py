from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentCRUDTests(TestCase):
    """Test suite covering Student model and CRUD views."""

    def setUp(self):
        self.student = Student.objects.create(
            name='Saidul Islam Ropak',
            email='ropak@example.com',
            age=24,
            department='Computer Science',
        )

    def test_student_str(self):
        self.assertEqual(str(self.student), 'Saidul Islam Ropak (Computer Science)')

    def test_student_list_view(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Saidul Islam Ropak')
        self.assertContains(response, 'ropak@example.com')
        self.assertContains(response, 'Computer Science')

    def test_add_student_view_creates_record(self):
        payload = {
            'name': 'Ayesha Rahman',
            'email': 'ayesha@example.com',
            'age': 21,
            'department': 'Software Engineering',
        }
        response = self.client.post(reverse('add_student'), payload)
        self.assertRedirects(response, reverse('student_list'))
        self.assertEqual(Student.objects.count(), 2)
        self.assertTrue(Student.objects.filter(email='ayesha@example.com').exists())

    def test_add_student_rejects_invalid_age(self):
        payload = {
            'name': 'Invalid Age',
            'email': 'invalid@example.com',
            'age': 0,
            'department': 'Physics',
        }
        response = self.client.post(reverse('add_student'), payload)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="form-error-summary"')
        self.assertContains(response, 'aria-invalid="true"')
        self.assertEqual(Student.objects.count(), 1)

    def test_update_student_view(self):
        payload = {
            'name': 'Saidul Ropak',
            'email': 'ropak.updated@example.com',
            'age': 25,
            'department': 'AI & Data Science',
        }
        response = self.client.post(
            reverse('update_student', args=[self.student.pk]),
            payload,
        )
        self.assertRedirects(response, reverse('student_list'))
        self.student.refresh_from_db()
        self.assertEqual(self.student.name, 'Saidul Ropak')
        self.assertEqual(self.student.email, 'ropak.updated@example.com')
        self.assertEqual(self.student.age, 25)
        self.assertEqual(self.student.department, 'AI & Data Science')

    def test_delete_student_confirmation_and_post(self):
        get_response = self.client.get(
            reverse('delete_student', args=[self.student.pk])
        )
        self.assertEqual(get_response.status_code, 200)
        self.assertContains(get_response, 'Saidul Islam Ropak')

        post_response = self.client.post(
            reverse('delete_student', args=[self.student.pk])
        )
        self.assertRedirects(post_response, reverse('student_list'))
        self.assertEqual(Student.objects.count(), 0)
