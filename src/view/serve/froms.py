from django import forms
from meal.models import Served

class ServedForm(forms.ModelForm):
    class Meta:
        model = Served
        fields = ['meal', 'served_by', 'served_to', 'amount']
        widgets = {
            'meal': forms.Select(attrs={'class': 'form-control select2'}),
            'served_by': forms.Select(attrs={'class': 'form-control select2'}),
            'served_to': forms.Select(attrs={'class': 'form-control select2'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
        }
