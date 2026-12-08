from django import forms
from .models import Capsule


class CapsuleForm(forms.ModelForm):
    class Meta:
        model = Capsule
        fields = ['title', 'message', 'unlock_at']
        widgets = {
            'unlock_at': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),
        }