from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from payroll.models import *

@login_required
def homepage(req):
    return render(req,'home.html')

def signuppage(req):
    if req.method=='POST':
        username=req.POST.get('username')
        email=req.POST.get('email')
        password=req.POST.get('password')
        confirm_password=req.POST.get('confirm_password')

        if password==confirm_password:
            AuthUserModel.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            return redirect('loginpage')
    return render(req,'signup.html')

def loginpage(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')

        user=authenticate(req,username=username,password=password)
        
        if user:
            login(req,user)
            return redirect('homepage')
        
    return render(req,'login.html')

def logoutpage(req):
    logout(req)
    return redirect('loginpage')