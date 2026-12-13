from django.urls import path, include
from . import views

urlpatterns = [
    path('register/', views.Register.as_view()),
    path('login/', views.LoginAuth.as_view()),
    path('logout/', views.LogoutAuth.as_view()),
    path('profile/', views.ProfileView.as_view(), name = 'profile'),
    path('captcha/', include('captcha.urls')),
]