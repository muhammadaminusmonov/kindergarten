from django import forms
from ingredient.models import Ingredient, IngredientDelivered


class IngredientForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ['name', 'amount']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter ingredient name'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control ', 'placeholder': 'Enter ingredient amount'}),
        }


class IngredientDeliveredForm(forms.ModelForm):
    class Meta:
        model = IngredientDelivered
        fields = ['name', 'amount', 'expiry_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter ingredient name'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control ', 'placeholder': 'Enter ingredient amount'}),
            'expiry_date': forms.DateInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter expiry date', 'type': 'date'}
            ),
        }
