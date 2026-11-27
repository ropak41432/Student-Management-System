from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    """ModelForm for creating and updating Student records."""

    class Meta:
        model = Student
        fields = ['name', 'email', 'age', 'department']
        labels = {
            'name': 'Full name',
            'email': 'Email address',
            'age': 'Age',
            'department': 'Department',
        }
        error_messages = {
            'name': {
                'required': 'Please enter the student name.',
                'max_length': 'Name cannot exceed 100 characters.',
            },
            'email': {
                'required': 'Please enter an email address.',
                'invalid': 'Enter a valid email address (for example, name@gmail.com).',
            },
            'age': {
                'required': 'Please enter the student age.',
                'invalid': 'Age must be a whole number.',
            },
            'department': {
                'required': 'Please enter the department name.',
                'max_length': 'Department cannot exceed 100 characters.',
            },
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full name',
                'autocomplete': 'name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'name@gmail.com',
                'autocomplete': 'email',
            }),
            'age': forms.TextInput(attrs={
                'class': 'form-control',
                'inputmode': 'numeric',
                'pattern': '[0-9]*',
                'placeholder': '22',
            }),
            'department': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Chemistry',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if self.is_bound and field_name in self.errors:
                existing_classes = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = f'{existing_classes} is-invalid'.strip()
                field.widget.attrs['aria-invalid'] = 'true'
                field.widget.attrs['aria-describedby'] = f'error_{field_name}'

    def clean_age(self):
        """Ensure student age is within a realistic positive range."""
        age = self.cleaned_data.get('age')
        if age is not None and (age < 1 or age > 120):
            raise forms.ValidationError('Age must be between 1 and 120.')
        return age
