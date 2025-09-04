from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Profile

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto login after registration
            return redirect("profile")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})

@login_required(login_url="/register/")  # redirect anonymous users to register/login
def profile(request):
    profile = Profile.objects.get(user=request.user)
    return render(request, "profile.html", {"profile": profile})
