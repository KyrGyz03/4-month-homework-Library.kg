from django import forms
from django.contrib.auth.forms import UserCreationForm
from users.models import CustomUser
from captcha.fields import CaptchaField

GENDER = (
    ('М', 'М'),
    ('Ж', 'Ж'),
    ('Другое', 'Другое'),
)

class CustomRegisterForm(UserCreationForm):
    photo = forms.ImageField(required=True)
    phone_number = forms.CharField(max_length=20, initial='+996', required=True)
    gender = forms.ChoiceField(choices=GENDER, required=True)
    experience = forms.CharField(max_length=500, required=True)

    class Meta:
        model = CustomUser
        fields = (
            'username',
            'password1',
            'password2',
            'first_name',
            'last_name',
            'email',
            'photo',
            'phone_number',
            'experience',
            'gender',
        )

    captcha = CaptchaField(label='Введите текст с картинки')
    def save(self, commit=True):
        user = super(CustomRegisterForm, self).save(commit=False)
        if commit:
            user.save()
        return user