from django import forms
from meal.models import Meal, MealIngredient


class MealForm(forms.ModelForm):
    class Meta:
        model = Meal
        fields = ['name', 'status', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter meal name'}),
            'status': forms.Select(attrs={'class': 'form-control select2'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description'}),
        }

class MealIngredientForm(forms.ModelForm):
    class Meta:
        model = MealIngredient
        fields = ['meal', 'ingredient', 'amount']
        widgets = {
            'meal': forms.Select(attrs={'class': 'form-control select2'}),
            'ingredient': forms.Select(attrs={'class': 'form-control select2'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control ', 'placeholder': 'Enter ingredient amount'}),
        }