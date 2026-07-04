from django.shortcuts import render, redirect
# Forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from django.db import IntegrityError
# Create your views here.

def home(request):
    return render(request, 'home.html')

def signup(request):

    if request.method == 'GET':
        return render(request, 'signup.html', {
        "form": UserCreationForm
    })
    else:
        print('Obteniendo datos...')
        print(request.POST)
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(
                    username=request.POST['username'],
                    password=request.POST['password1']
                )
                user.save()
                login(request, user)
                return redirect('tasks')
            except IntegrityError:
                return render(request, 'signup.html', {
                    "form": UserCreationForm,
                    "error": "El usuario ya existe"
                })
        return render(request, 'signup.html', {
            "form": UserCreationForm,
            "error": "La contraseñas no coinciden"
        })

def task(request):
    return render(request, 'task.html')

def signout(request):
    logout(request)
    return redirect('home')