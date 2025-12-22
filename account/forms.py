from django import forms
from account.models import User, Profile

COMMON_INPUT_CLASSES = (
    "w-full px-4 py-2 rounded-lg "
    "bg-darkMatte border border-gray-700 "
    "text-gray-200 placeholder-gray-500 "
    "focus:outline-none focus:ring-2 focus:ring-orangeAccent"
)

class RegistrationForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'placehoder':'name@example.com', 'class': COMMON_INPUT_CLASSES}), error_messages={"required": "Enter the valid email address."})
    username = forms.CharField(widget=forms.TextInput(attrs={'class': COMMON_INPUT_CLASSES}), error_messages={"required": "Enter your unique username."})
    dob = forms.DateField(widget=forms.DateInput(attrs={'placeholder':'YYYT-MM-DD', 'class': COMMON_INPUT_CLASSES}), input_formats=['%Y-%m-%d'], error_messages={"required": "Enter valid date"})
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': COMMON_INPUT_CLASSES}), error_messages={"required": "Please enter your password."})
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': COMMON_INPUT_CLASSES}), error_messages={"required": "password not matched."})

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
            raise forms.ValidationError("A user with this email already exists.")        
        return email
    
    def clean_username(self):
        username = self.cleaned_data.get('username')

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("A user with this username already exists.") 
        return username

# class ProfileForm(forms.ModelForm):
#     name = forms.CharField(widget=forms.TextInput(attrs={'class':COMMON_INPUT_CLASSES}))
#     bio = forms.CharField(widget=forms.TextInput(attrs={'class':COMMON_INPUT_CLASSES}), required=False)
#     profile_picture = forms.ImageField(label='Choose Image', help_text="Profile Picture", required=False)

#     class Meta:
#         model = Profile
#         fields = ['name', 'bio', 'profile_picture']

class ProfileUpdateForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class':COMMON_INPUT_CLASSES}))
    bio = forms.CharField(widget=forms.TextInput(attrs={'class':COMMON_INPUT_CLASSES}), required=False)
    profile_picture = forms.ImageField(required=False)
    class Meta:
        model = Profile
        fields = ['name', 'bio', 'profile_picture']

        widgets = {
            "profile_picture": forms.ClearableFileInput(
                attrs={"class": "w-full text-gray-300"},
                
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["profile_picture"].widget.profile_picture_label = ""