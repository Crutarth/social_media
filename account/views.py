from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import View, UpdateView, ListView, CreateView
from django.urls import reverse_lazy
from account.forms import RegistrationForm, ProfileUpdateForm
from django.contrib.auth import authenticate, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LogoutView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_control
from django.contrib import messages
from account.models import User, Profile
from post.models import Post, Like

# Create your views here.
class Home(View):
    template_name = 'account/home.html'
    def get(self, request):
        return render(request, self.template_name)
    
class LoginView(View):
    template_name = 'account/login.html'
    initial = {"key": "value"}
    form_class = RegistrationForm

    def get(self, request, *args, **kwargs):
        form = self.form_class(initial=self.initial)
        return render(request, self.template_name, {"form": form})

    def post(self, request, *args, **kwargs):
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not email or not password:
            messages.error(request, "Both fields are required.")
            return redirect('login')
        
        try:
            user = User.objects.get(email=email)
        except:
            messages.error(request, "Invalid email or password.")
            return redirect('login')

        user = authenticate(request, email=email, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('feed')
        else:
            print("Invalid email or password.")
            messages.error(request, "Invalid email or password.")
            return render(request, self.template_name,)
        

class RegistrationView(View):
    form_class = RegistrationForm
    initial = {"key": "value"}
    template_name = 'account/registration.html'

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
            Profile.objects.create(user=data)
            messages.success(request, "Registered Successfully")
            return redirect("login")

        return render(request, self.template_name, {"form": form})
    
class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileUpdateForm
    template_name = 'account/profile_edit.html'
    success_url = reverse_lazy('profile')
    def get_object(self, queryset=None):
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        return profile
    
class FeedListView(LoginRequiredMixin, ListView):
    model = Post
    queryset = Post.objects.order_by('-created_at')
    template_name = "account/feed.html"
    context_object_name = 'posts'

@method_decorator(cache_control(no_cache=True, must_revalidate=True, no_store=True), name='dispatch')
class ProfileView(LoginRequiredMixin, View):
    template_name = 'account/profile.html'
    def get(self, request):
        posts = Post.objects.filter(user_id=self.request.user).order_by('-created_at')
        liked_posts = Like.objects.filter(user_id=self.request.user)
        if request.user.id == None: 
            return redirect('login')
        return render(request, self.template_name, {'posts':posts, 'liked_posts':liked_posts})    


def error_404_view(request, exception):
    return render(request, 'account/error404.html')