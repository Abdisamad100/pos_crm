from django import forms

from .models import Customer


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'email', 'phone', 'loyalty_points', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 4}),
        }
