from django.shortcuts import render, redirect
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm

# Create your views here.

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect("login")
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegisterForm()
    
    return render(request, "users/register.html", {"form": form})

# @login_required(login_url="login")
def logout(request):
    auth_logout(request)
    messages.success(request, "You have been logged out successfully!")
    return redirect("login")

@login_required(login_url="login")
def profile(request):
    context = {
        "user": request.user,
    }
    return render(request, "users/profile.html", context)
