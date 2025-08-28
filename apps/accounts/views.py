from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm, RegisterForm
from .models import Profile
from django.contrib.auth.models import User

def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request, username=form.cleaned_data["username"], password=form.cleaned_data["password"]
        )
        if user:
            login(request, user)
            return redirect("/cabinet/")
        else:
            form.add_error(None, "Неверные данные")
    return render(request, "accounts/login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("/")

def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user: User = form.save(commit=False)
        user.set_password(form.cleaned_data["password"])
        user.save()
        Profile.objects.create(user=user, role="client")
        login(request, user)
        return redirect("/cabinet/")
    return render(request, "accounts/register.html", {"form": form})

@login_required
def profile_view(request):
    return render(request, "accounts/profile.html")
