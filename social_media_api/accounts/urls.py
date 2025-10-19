# accounts/urls.py
from django.urls import path
from .views import RegistrationView, LoginView, ProfileManagementView

urlpatterns = [
    path('register/', RegistrationView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('profile/', ProfileManagementView.as_view(), name='profile'),
]