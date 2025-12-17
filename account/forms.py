from django import forms
from account.models import User, Profile

class RegistrationForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput())
    username = forms.CharField(widget=forms.TextInput())
    dob = forms.DateField(widget=forms.DateInput())
    password = forms.CharField(widget=forms.PasswordInput())
    confirm_password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = User
        fields = ['email', 'username', 'password', 'confirm_password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            self.add_error('confirm_password', "Password and Confirm Password do not match.")
        return cleaned_data
    
    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("A User with this email already exists.")        
        return email
    

# class LoginForm(forms.Form):
#     email = forms.CharField()
#     username = forms.CharField(widget=forms.TextInput())
#     password = forms.CharField(widget=forms.PasswordInput())

#     class Meta:
#         model = User
#         fields = ['email', 'password',]


class ProfileForm(forms.ModelForm):
    # user = forms.CharField()
    name = forms.CharField()
    bio = forms.CharField()
    profile_picture = forms.ImageField(label='Choose Image', help_text="Profile Picture",)

    class Meta:
        model = Profile
        fields = ['name', 'bio', 'profile_picture']

    def clean(self):
        cleaned_data = super().clean()
        # name = cleaned_data.get('name')
        # bio = cleaned_data.get('bio')
        # profile_picture = cleaned_data.get('profile_picture')
        return cleaned_data
    

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['name', 'bio', 'profile_picture']