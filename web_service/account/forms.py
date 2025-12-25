from django import forms
from django.contrib.auth.models import User
from .models import Profile

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


# class UserRegistrationForm(forms.ModelForm):
#     password = forms.CharField(label='Password',
#                                 widget=forms.PasswordInput)
#     password2 = forms.CharField(label='Repeat password',
#                                 widget=forms.PasswordInput)
#     class Meta:
#         model = User
#         fields = ['username', 'first_name', 'email']    

#     def clean_password2(self):
#         cd = self.cleaned_data
#         if cd['password'] != cd['password2']:
#             raise forms.ValidationError('Passwords don\'t match.')
#         return cd['password2']
    


class UserRegistrationForm(forms.ModelForm):
    age = forms.IntegerField(
        label='Сколько вам лет',
        min_value=1,
        max_value=120
    )

    password = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'email']

    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password'] != cd['password2']:
            raise forms.ValidationError("Passwords don't match")
        return cd['password2']

    def clean_age(self):
        age = self.cleaned_data['age']
        # if age < 18:
        #     raise forms.ValidationError('Только с 18 лет')
        return age