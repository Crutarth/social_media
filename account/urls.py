from django.urls import path
from account.views import RegistrationView, LoginView, Home, LogoutView, ProfileView, FeedListView, ProfileUpdateView

urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('registration/', RegistrationView.as_view(), name='registration'),
    path('login/', LoginView.as_view(), name='login'),
    path('feed/', FeedListView.as_view(), name='feed'),
    path('profile/', ProfileView.as_view(), name='profile'),
    # path('profile/edit/', ProfileAdd.as_view(), name='profile_edit'),
    path('profile/edit/', ProfileUpdateView.as_view(), name='profile_edit'),
    path('logout/', LogoutView.as_view(template_name='account/login.html'), name='logout'),
]
