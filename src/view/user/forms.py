from django import forms
from user.models import User


class UserForm(forms.ModelForm):
    password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter password'}),
        help_text="Leave blank to keep the current password."
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'role', 'gender', 'age', 'salary', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter username'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter first name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter last name'}),
            'role': forms.Select(attrs={'class': 'form-control select2'}),
            'gender': forms.Select(attrs={'class': 'form-control select2'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter age'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter salary'}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        raw_password = self.cleaned_data.get('password')

        if raw_password:
            user.set_password(raw_password)
        elif self.instance.pk:
            existing_user = User.objects.get(pk=self.instance.pk)
            user.password = existing_user.password

        if commit:
            user.save()
        return user
