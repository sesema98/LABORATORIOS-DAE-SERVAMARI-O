from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import LibraryUserRegistrationForm, LibraryUserUpdateForm

# Registro de usuarios
def register(request):
    if request.method == "POST":
        form = LibraryUserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")  # redirige al login
    else:
        form = LibraryUserRegistrationForm()
    return render(request, "users/register.html", {"form": form})

# Perfil de usuario (edición de datos)
@login_required
def profile(request):
    if request.method == "POST":
        form = LibraryUserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = LibraryUserUpdateForm(instance=request.user)
    return render(request, "users/profile.html", {"form": form})
