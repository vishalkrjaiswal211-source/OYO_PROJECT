from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login as auth_login, logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegisterForm
# Create your views here.
def register(req):
    if req.method == 'POST':
        form = RegisterForm(req.POST)
        if form.is_valid():
            user = form.save()
            auth_login(req,user)
            messages.success(req,"Registeration succesful!")
            return redirect('login')
    else:
        form = RegisterForm()
    
    return render(req,"accounts/register.html",{'register_form':form,'login_form':AuthenticationForm()})


def login(req):
    if req.method == "POST":
        form = AuthenticationForm(req,data=req.POST)
        if form .is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username,password=password)
            if user is not None:
                auth_login(req,user)
                messages.success(req,f"welcome back,{username}!")
                return redirect('home')
            messages.error(req,"invaild username or password.")
    else:
        form = AuthenticationForm()
    return render(req,"accounts/login.html",{'register_form':RegisterForm(),'login_form': form})

def logout(req):
    auth_logout(req)
    messages.info(req, "Logged out successfully.")
    return redirect('login')