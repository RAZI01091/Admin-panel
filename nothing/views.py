from django.shortcuts import render,redirect
from . import forms
from . forms import Registerform,Loginform,Adduser,Edituser
from django.contrib.auth.hashers import make_password,check_password
from .models import table
from django.contrib import messages

# Create your views here.
def signup(request):
   form=Registerform()  
   if request.method=='POST':
      form=Registerform(request.POST)
      if form.is_valid():
      #  hash password
       hey=form.save(commit=False)
       hey.password=make_password(hey.password)

      
       username=form.cleaned_data['username']
       if table.objects.filter(username=username).exists():
         messages.error(request,'Username already exists')
         return render(request,'signup.html',{'form':form})
      hey.is_active=True        
      hey.save()
      return redirect('login')

   
   return render(request,'signup.html',{'form':form}) 

def login(request):
  form=Loginform()
  if request.method=='POST':
    form=Loginform(request.POST)
    if form.is_valid():
      username=form.cleaned_data['username']
      if table.objects.filter(username=username).exists():
        password=form.cleaned_data['password']
        
        userdetails=table.objects.get(username=username)
        if check_password(password,userdetails.password):
          if userdetails.is_active==False:

            messages.error(request,'You are blocked')
          else:
            return redirect('admin')
        else:
          messages.error(request,'Incorrect password')

      else:
        messages.error(request,' Incorrect username')

      
  


  return render(request,'login.html',{'pform':form})


def admin (request):

  var=table.objects.all()
  dict={
    'data':var
  }
  return render(request,'adminpanel.html',dict)

def adduser(request):
  form=Adduser()
  if request.method=='POST':
    form=Adduser(request.POST)
    if form.is_valid():

      hello=form.save(commit=False)
      hello.password=make_password(hello.password)
      
      username=form.cleaned_data['username']
      if table.objects.filter(username=username).exists():
        messages.error(request,'Username Already exits')
        return render(request,'adduser.html',{'form':form})
      hello.save()
      return redirect('admin')
      
  return render(request,'adduser.html',{'form':form})
 


def delete(request,id):
  table.objects.get(id=id).delete()
  
  return redirect('admin')


def block(request,id):
  data=table.objects.get(id=id)
  if data.is_active==True:
    data.is_active=False
  elif data.is_active==False:
    data.is_active=True

  data.save()
  return redirect('admin')

  

def edit(request,id):
  user=table.objects.get(id=id)
  form=Edituser(instance=user)
  dict={
    'key':form
  }
  
  return render(request,'edit.html',dict)



