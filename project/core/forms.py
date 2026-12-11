from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['client', 'name', 'description', 'keywords', 'status']
        widgets = {
            'keywords': forms.TextInput(attrs={'placeholder': 'Enter comma-separated keywords (e.g. django, python, web)'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }
