from django import forms
from django.core.validators import RegexValidator
from .models import Contact


class ContactForm(forms.ModelForm):
    # Only numbers allowed in phone
    phone_validator = RegexValidator(
        regex=r'^\d{11}$',
        message="Phone number must contain only 11 digits."
    )

    phone = forms.CharField(
        validators=[phone_validator],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your phone number',
            'pattern': '[0-9]+',          # Browser side validation
            'title': 'Only numbers are allowed'
        })
    )

    class Meta:
        model = Contact
        fields = ['name', 'email', 'address', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'your.email@example.com'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Your address',
                'rows': 3
            }),
        }