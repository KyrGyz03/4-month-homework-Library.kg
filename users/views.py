from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from users.models import CustomUser
from users.forms import CustomRegisterForm
# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form_user = CustomRegisterForm(request.POST, request.FILES)
        if form_user.is_valid():
            form_user.save()
            return redirect('/login/')
    else:
        form_user = CustomRegisterForm()
    return render (request, 'registration.html', {'form': form_user})

def auth_login(request):
    if request.method == 'POST':
        form_user = AuthenticationForm(data = request.POST)
        if form_user.is_valid():
            user = form_user.get_user()
            login(request, user)
            return redirect('/profile/')
    else:
        form_user = AuthenticationForm()
    return render(request, 'login.html', {'form': form_user})

def auth_logout(request):
    logout(request)
    return redirect('/login/')

def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('/login/')

    user = CustomUser.objects.get(id = request.user.id)
    return render(request, 'profile.html', {'user': user})