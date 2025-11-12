from django import forms
from .models import table
from . import models


class Registerform(forms.ModelForm):
    username=forms.CharField(widget=forms.TextInput())
    email=forms.EmailField(widget=forms.EmailInput())
    password=forms.CharField(widget=forms.PasswordInput)
    confirm_password=forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model=table
        fields=['username','email','password']

    def clean(self):
            cleaned_data=super().clean()
            password=cleaned_data.get("password")
            confirm_password=cleaned_data.get("confirm_password")

            if password !=confirm_password:
                raise forms.ValidationError("password do not match")
            
            return cleaned_data



class Loginform(forms.ModelForm): 
     username=forms.CharField(widget=forms.TextInput())
     password=forms.CharField(widget=forms.PasswordInput())
     class Meta:
          model=table 
          fields=['username','password']

class Adduser(forms.ModelForm):
     username=forms.CharField(widget=forms.TextInput())
     email=forms.CharField(widget=forms.EmailInput())
     password=forms.CharField(widget=forms.PasswordInput())  
     class Meta:
          model=table
          fields=['username','email','password']        

class Edituser(forms.ModelForm):
     username=forms.CharField(widget=forms.TextInput())
     email=forms.EmailField(widget=forms.EmailInput())

     class Meta:
          model=table
          fields=['username','email']
     
    
    


    