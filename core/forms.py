from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import UserModel, Todos

class SignupForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ["username", "email"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # help_textlarni bo'sh qilamiz
        self.fields['username'].help_text = ''
        self.fields['password1'].help_text = ''
        self.fields['password2'].help_text = ''


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todos
        fields = ['title', 'description']