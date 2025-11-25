import re

from datetime import datetime
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

from .models import *

from django.contrib.auth.forms import PasswordChangeForm
import logging

logger=logging.getLogger("django")



# Create your views here.
# @login_required(login_url='log_in')
def index(request):
    category=None
    momo=None

    try:
           
        cateid=request.GET.get('category')
        # print(type(cateid))
        
        if cateid:
            momo=Momo.objects.filter(category=cateid)
        else:
            momo=Momo.objects.all()
        
        category=Category.objects.all()
        
        if request.method== 'POST':
            data=request.POST
            
            name=data['name']
            message=data['message']
            email=data['email']
            phone=data['phone']
            
            Contact.objects.create(name=name,message=message,email=email,phone=phone)
            return redirect('index')
    except Exception as e:
        logger.error(e,exc_info=True)
    
    
    
    context={
        'category':category,
        "momo":momo,
        'date':datetime.now()
        
        }
    return render(request,'core/index.html',context)

@login_required(login_url='log_in')
def about(request):
    return render(request,'core/about.html')
def contact(request):
    return render(request,'core/contact.html')

@login_required(login_url='log_in')
def menu(request):
    return render(request,'core/menu.html')


def service(request):
    return render(request,'core/services.html')

'''

===============================================================================================
===============================================================================================
                               authentication Part
===============================================================================================
===============================================================================================
'''



def log_in(request):
    
    if request.method == 'POST':
        username=request.POST.get("username") #sujan10
        password=request.POST.get('password') #Ramm710@
        remember_me=request.POST.get("remember_me") #on or None
        
        if not User.objects.filter(username=username).exists():
            messages.error(request,"username is not register yet!!!!")
            return redirect('log_in')
        
        user=authenticate(username=username,password=password) #None
        
        if user is not None:
            login(request,user)
            if remember_me:
                request.session.set_expiry(12000000)
            else:
                request.session.set_expiry(0)
            
            next=request.POST.get('next',"") #/menu/
            
            return redirect(next if next else "index")
        else:
            messages.error(request,"Invalid Password!!!!!")
            return redirect("log_in")
    next=request.GET.get("next","") #/menu/
    return render(request,'accounts/login.html',{'next':next})

def register(request):
    if request.method == 'POST':
        fname=request.POST['first_name'] #sujan
        lname=request.POST['last_name'] #thadarai
        username=request.POST['username'] #sujan10
        email=request.POST['email'] #sujan@gmail.copm
        password=request.POST['password'] #abc
        password1=request.POST['password1'] #abc
        
        if password1 == password:
            
            if not re.search(r"[A-Z]",password):
                messages.error(request,"your password must contain at least one upper case")
                return redirect('register')
            if not re.search(r"\d",password):
                messages.error(request,"your password must contain at least one digit")
                return redirect('register')
            
            if User.objects.filter(username=username).exists():
                messages.error(request,"username is already exists")
                return redirect('register')
            if User.objects.filter(email=email).exists():
                messages.error(request,"email is already exists")
                return redirect('register')
            

            try:
                validate_password(password) #123
                User.objects.create_user(first_name=fname,last_name=lname,username=username,email=email,password=password)
                messages.success(request,'your account succeffully register !!!')
                return redirect("register")
            except ValidationError as e:
                for error in e.messages:
                    messages.error(request,error)
                return redirect('register')
                
        else:
            messages.error(request,"password and confirm password doesnot match!!!")
            return redirect("register")
    return render(request,'accounts/register.html')

def log_out(request):
    logout(request)
    return redirect('log_in')
    
    
@login_required(login_url='log_in')   
def change_password(request):
    form=PasswordChangeForm(user=request.user)
    if request.method == 'POST':
        form=PasswordChangeForm(user=request.user,data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('log_in')

        
    return render(request,'accounts/change_password.html',{"form":form})