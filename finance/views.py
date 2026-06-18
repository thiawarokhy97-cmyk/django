from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm, LoginForm
from django.contrib.auth import login,logout 

# Create your views here.

def home(request):
    return render(request, 'index.html')

def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password1'])
        user.save()
        return redirect('login')

    return render(request, 'register.html', {'form': form})  

       
def login_vue(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.cleaned_data['user']
        if not request.POST.get('remember_me'):
            request.session.set_expiry(0)
        login(request,user)
        return redirect('dashboard')
    return render(request, 'login.html', {'form': form})

def logout_user(request):
    logout(request)
    return redirect('login')

@login_required
def index(request):
    return render(request, 'index.html')

    