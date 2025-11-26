from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User   # Django’s User model

def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")  
        password = request.POST.get("password")

       
        if User.objects.filter(username=username).exists():
            return render(request, 'users/signup.html', {'error': 'Username already exists'})
        if User.objects.filter(email=email).exists():
            return render(request, 'users/signup.html', {'error': 'Email already exists'})

        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        return redirect('login')

    return render(request, 'users/signup.html')


def signin(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('pets/home/')  
        else:
            return render(request, 'users/login.html', {'error': 'Invalid credentials'})

    return render(request, 'users/login.html')


def signout(request):
    logout(request)
    return redirect('login')
