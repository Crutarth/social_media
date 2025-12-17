from django.db import models
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin

# Create Custom User Model
class UserManager(BaseUserManager):
    def create_user(self, email, password=None):
        # create and saves user with given email
        if not email:
            raise ValueError("user must have valid email.")
        user = self.model(email=self.normalize_email(email))
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_staff', True)
        if extra_fields.get('is_superuser') is not True:
            raise ValueError("superuser must have is_superuser=True")
        if extra_fields.get('is_active') is not True:
            raise ValueError("superuser must have is_active=True")
        if extra_fields.get('is_staff') is not True:
            raise ValueError("superuser must have is_staff=True")
        
        # create and saves user with given email
        user = self.create_user(email, password)
        user.is_superuser = True
        user.is_active = True
        user.is_staff = True
        user.save(using=self._db)
        return user
        

# Create your models here.
class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(max_length=255, unique=True)
    username = models.CharField(max_length=255, unique=True, blank=True)
    dob = models.DateField(blank=True, null=True)
    # password = models.CharField()
    is_superuser = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()


    def __str__(self):
        return self.email
    
    def has_perm(self, perm, obj=None):
        "Does the User have a Specific Permission?"
        # only superuser have permission to access all data
        return self.is_superuser
    
    def has_module_perms(self, app_label):
        "Does the user have permission to view app 'app_label'? "
        return self.is_superuser
    


class Profile(models.Model):
    # username = models.OneToOneField(User, on_delete=models.CASCADE)
    # dob = models.OneToOneField(User, on_delete=models.CASCADE)
    # email = models.OneToOneField(User, on_delete=models.CASCADE)
    user = models.OneToOneField(User, primary_key=True, related_name='profile', on_delete=models.CASCADE, blank=True)    
    name = models.CharField(max_length=150, blank=True, null=True)
    bio = models.CharField(max_length=255, blank=True, null=True)
    profile_picture = models.ImageField(upload_to="profile_pics/", null=True, blank=True)

    # def profile_picture(instance, filename):
    #     return f"profile_pictures/{instance.user.username}/{filename}"
    
    def __str__(self):
        return self.user.username



