from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import View, UpdateView, ListView
from django.urls import reverse_lazy
from account.forms import RegistrationForm, ProfileForm, ProfileUpdateForm
from django.http import HttpResponseRedirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LogoutView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_control
from django.contrib import messages
from account.models import User, Profile
from post.models import Post

# Create your views here.
class Home(View):
    template_name = 'account/home.html'
    def get(self, request):
        return render(request, self.template_name)
    
# def home(request):
#     return render(request, 'account/home.html')

class LoginView(View):
    template_name = 'account/login.html'
    initial = {"key": "value"}
    form_class = RegistrationForm

    def get(self, request, *args, **kwargs):
        form = self.form_class(initial=self.initial)
        return render(request, self.template_name, {"form": form})

    def post(self, request, *args, **kwargs):
        email = request.POST.get('email')
        # username = request.POST.get('username')
        password = request.POST.get('password')

        # if request.user.is_authenticated: 
        #     return redirect('home')

        if not email or not password:
            messages.error(request, "Both fields are required.")
            return redirect('login')
        
        try:
            user = User.objects.get(email=email)
        except:
            messages.error(request, "Invalid email or password.")
            return redirect('login')

        user = authenticate(request, email=email, password=password)
        print("check karyu")
        
        if user is not None:
            login(request, user)
            print("login thai gyu")
            return redirect('feed')
        else:
            print("Invalid email or password.")
            messages.error(request, "Invalid email or password.")
            # return redirect('login')
            return render(request, self.template_name,)
        

class RegistrationView(View):
    form_class = RegistrationForm
    initial = {"key": "value"}
    template_name = 'account/registration.html'
    # success_url = reverse_lazy('registration')

    def get(self, request, *args, **kwargs):
        form = self.form_class(initial=self.initial)
        return render(request, self.template_name, {"form": form})
    
    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        if form.is_valid():
            data = User()
            data.email = form.cleaned_data['email']
            data.username = form.cleaned_data['username']
            data.dob = form.cleaned_data['dob']
            data.set_password(form.cleaned_data['password'])
            data.save()
            obj = Profile.objects.create(user=data)
            print(obj)
            messages.success(request, "registered Successfully")
            return redirect("login")

        return render(request, self.template_name, {"form": form})
    

class ProfileAdd(View):
    template_name = 'account/profile_edit.html'
    initial = {"key": "value"}
    form_class = ProfileForm
    # success_url = 'account/profile.html'

    def get(self, request, *args, **kwargs):
        form = self.form_class(initial=self.initial)
        # user = get_object_or_404(User, username=username)
        return render(request, self.template_name, {"form": form})
    
    def user_profile(self, request, email):
        user = get_object_or_404(User, email=email)
        return render(request, self.template_name, {'user':user})
    
    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST, request.FILES)
        for key in request.POST:
            print(f"{key} --- {request.POST[key]}")
        for key in request.FILES:
            print(f"{key} --- {request.FILES[key]}")
            current_user= request.user
            print(current_user.id)
        if form.is_valid():
            # user = form.cleaned_data['user']
            user = request.user
            name = form.cleaned_data['name']
            bio = form.cleaned_data['bio']
            profile_picture = form.cleaned_data['profile_picture']
            detail = Profile(user, name, bio, profile_picture)
            detail.save()
            print('data saved')
            messages.success(request, "Added Successfully")
            # if not detail.save():
            #     return redirect('profile')
            return redirect ('profile')
            # return redirect('profile_edit')
        print(form.errors)
        return render(request, self.template_name, {"form": form})

class FeedListView(ListView):
    model = Post
    queryset = Post.objects.order_by('-created_at')
    template_name = "account/feed.html"
    context_object_name = 'posts'

# class FeedView(View):
#     template_name = 'account/feed.html'
#     def get(self, request,):
#         print(request.user.id)
#         if request.user.id == None: 
#             return redirect('login')
#         # user = User.objects.get(id=)
#         # print(user)
#         return render(request, self.template_name)


class ProfileView(View):
    template_name = 'account/profile.html'
    @method_decorator(cache_control(no_cache=True, must_revalidate=True, no_store=True))
    # @cache_control(no_cache=True, must_revalidate=True, no_store=True)
    def get(self, request):
        # print(request.user.id)
        if request.user.id == None: 
            return redirect('login')
        return render(request, self.template_name)


# class ProfileView(View):
#     template_name = 'account/profile.html'
#     initial = {"key": "value"}
#     form_class = ProfileForm

#     def get(self, request, *args, **kwargs):
#         user = self.form_class(initial=self.initial)
#         return render(request, self.template_name, {'user':user})


    # def user_profile(self, request, email):
    #     user = get_object_or_404(User, email=email)
    #     if user:
    #         return redirect('profile')
    #     return render(request, self.template_name, {'user':user})



