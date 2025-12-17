from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm
from account.models import User, Profile

# Register your models here.
class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("email", "username",)

class UserModelAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    model = User
    list_display = ['id', 'email', 'username', 'is_active', 'is_staff', 'is_superuser', 'password']
    list_filter = ['is_superuser']
    fieldsets = [
        ('User Credentials', {'fields': ['email','password',]}),
        ('Personal Informations', {'fields': ['username',]}),
        ('Permissions', {'fields': ['is_active','is_staff','is_superuser',]})
    ]

    # for css
    add_fieldsets = [
        (None, {'classes':['wide'],
                'fields': ['email', 'username', 'password1', 'password2'],})
    ]

    search_fields = ['email']
    ordering = ['email', 'id']
    filter_horizontal = []

# register the new UserModelAdmin
admin.site.register(User, UserModelAdmin)


class ProfileAdmin(admin.ModelAdmin):
    model = Profile
    list_display = ['name', 'bio', 'profile_picture',]

admin.site.register(Profile, ProfileAdmin)