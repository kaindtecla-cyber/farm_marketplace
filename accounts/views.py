
from profile import Profile
from pyexpat.errors import messages
from urllib import request

from .models import User  
from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from .forms import UserRegisterForm
from django.contrib import messages

from django.db import IntegrityError

from django.contrib.auth import login

from django.shortcuts import render, redirect
from django.contrib.auth import login
from .models import User



def register(request):
    print("REGISTER VIEW CALLED")
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user_type = request.POST.get("user_type")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect("product_list")

        user = User.objects.create_user(
            username=username,
            password=password
        )

        user.user_type = user_type
        user.save()

        messages.success(request, "Account created successfully!")
        return redirect("login")

    return render(request, "accounts/register.html")



def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('product_list')

    return render(request, 'accounts/login.html', )


def user_logout(request):
    logout(request)
    return redirect('product_list')


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('login')   # or wherever you want users to land
