from users.models import CustomUser
from users.forms import CustomRegisterForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.views import generic

from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
class Register(generic.CreateView):
    template_name = 'registration.html'
    form_class = UserCreationForm
    success_url = '/login/'

    def form_valid(self, form):
        return super(Register, self).form_valid(form = form)
    

class LoginAuth(LoginView):
    template_name = 'login.html'

    def get_success_url(self):
        return self.get_redirect_url() or reverse_lazy('profile')

class LogoutAuth(LogoutView):
    next_page = reverse_lazy('home')

class ProfileView(LoginRequiredMixin, generic.DetailView):
    template_name = 'profile.html'
    model = User
    context_object_name = 'user'
    login_url = '/login/'

    def get_object(self, queryset = None):
        return self.request.user