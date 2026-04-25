from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import RegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from myapp.views import index

# Create your views here.

def home(request):
    return render(request,'users/home.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect ('users:login')
    form = RegisterForm()
    return render(request,'users/register.html',{'form':form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')   # or any page you want
    else:
        form = AuthenticationForm()

    return render(request, 'users/login.html', {'form': form})