from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    """ModelForm for creating and updating Student records."""

    class Meta:
        model = Student
        fields = ['name', 'email', 'age', 'department']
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
            described_by = []
            if field.help_text:
                described_by.append(f'help_{field_name}')
            if self.is_bound and field_name in self.errors:
                existing_classes = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = f'{existing_classes} is-invalid'.strip()
                field.widget.attrs['aria-invalid'] = 'true'
                described_by.append(f'error_{field_name}')
            if described_by:
                field.widget.attrs['aria-describedby'] = ' '.join(described_by)

    def clean_age(self):
        """Ensure student age is within a realistic positive range."""
        age = self.cleaned_data.get('age')
        if age is not None and (age < 1 or age > 120):
            raise forms.ValidationError('Age must be between 1 and 120.')
        return age
