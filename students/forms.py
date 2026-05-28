from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'full_name',
            'matric_number',
            'department',
            'level',
            'email',
            'phone',
            'passport'
        ]