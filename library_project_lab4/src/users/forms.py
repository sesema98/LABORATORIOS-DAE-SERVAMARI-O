from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import LibraryUser

# Formulario de registro
class LibraryUserRegistrationForm(UserCreationForm):
    class Meta:
        model = LibraryUser
        fields = ["username", "email", "first_name", "last_name", "password1", "password2"]

# Formulario de edición de perfil
class LibraryUserUpdateForm(forms.ModelForm):
    class Meta:
        model = LibraryUser
        fields = ["username", "email", "first_name", "last_name"]
