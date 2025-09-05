from django import forms
from kids.models import Group, Kids

class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name', 'status', 'kids_born_year']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter group name'}),
            'status': forms.Select(attrs={'class': 'form-control select2'}),
            'kids_born_year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter birth year'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # You can dynamically add any more logic here if needed in the future

class KidForm(forms.ModelForm):
    class Meta:
        model = Kids
        fields = [
            'full_name',
            'age',
            'dad_full_name',
            'mum_full_name',
            'dad_phone_number',
            'mum_phone_number',
            'group',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'dad_full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Father's Full Name"}),
            'mum_full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Mother's Full Name"}),
            'dad_phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Father's Phone"}),
            'mum_phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Mother's Phone"}),
            'group': forms.Select(attrs={'class': 'form-control'}),
        }