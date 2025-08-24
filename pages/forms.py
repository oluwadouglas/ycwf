from django import forms
from .models import ContactMessage

from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'phone', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Your Full Name', 'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Your Email', 'class': 'form-control'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': 'Your Phone', 'class': 'form-control'
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Type your message here...', 'class': 'form-control', 'rows': 6
            }),
        }
