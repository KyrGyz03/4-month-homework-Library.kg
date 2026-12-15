from django.urls import path, include
from . import views

urlpatterns = [
    path('register/', views.Register.as_view(), name = 'register'),
    path('login/', views.LoginAuth.as_view(), name = 'login'),
    path('logout/', views.LogoutAuth.as_view(), name='logout'),
    path('profile/', views.ProfileView.as_view(), name = 'profile'),
    path('captcha/', include('captcha.urls')),
]