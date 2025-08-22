from logging import PlaceHolder
from ecomapp.models import customer,contact
from django import forms
from django.core.exceptions import ValidationError
import re

class contactform(forms.ModelForm):
    class Meta():
        model  = contact 
        fields = ('name','email','message')
        widgets = {
                     'name'    : forms.TextInput(attrs={'class':'form-control input','PlaceHolder':'Enter Name'}),
                     'email'   : forms.EmailInput(attrs={'class':'form-control input','PlaceHolder':'Enter Email'}),
                     'message' : forms.Textarea(attrs={'class':'form-control input','PlaceHolder':'Enter Message'}),
                  }

class customerform(forms.ModelForm):
    class Meta():
        model  = customer 
        fields = ('first_name','last_name','email','phone','dob','address','password')
        widgets = {
                     'first_name'    : forms.TextInput(attrs={'class':'form-control input','PlaceHolder':'Enter First Name'}),
                     'last_name'     : forms.TextInput(attrs={'class':'form-control input','PlaceHolder':'Enter Last Name'}),
                     'email'         : forms.EmailInput(attrs={'class':'form-control input','PlaceHolder':'Enter Email'}),
                     'phone'         : forms.TextInput(attrs={'class':'form-control input','PlaceHolder':'Enter Phone'}),
                     'dob'           : forms.TextInput(attrs={'class':'form-control input','PlaceHolder':'Enter DOB'}),
                     'address'       : forms.Textarea(attrs={'class':'form-control input','PlaceHolder':'Enter Address'}),
                     'password'      : forms.PasswordInput(attrs={'class':'form-control input','PlaceHolder':'Enter Password'})
                  }
    
    def clean_first_name(self):
        first_name = self.cleaned_data.get("first_name")
        if any(ch.isdigit() for ch in first_name):
            raise forms.ValidationError('Enter proper name')
        return first_name

    def clean_last_name(self):
        last_name = self.cleaned_data.get("last_name")
        if any(ch.isdigit() for ch in last_name):
            raise forms.ValidationError('Enter proper name')
        return last_name

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")
        if any(not ch.isdigit() for ch in phone):
            raise forms.ValidationError('Enter a valid phone')
        return phone

    def clean_password(self):
        password = self.cleaned_data.get("password")
        if len(password) < 10:
            raise forms.ValidationError("Password must be at least 10 characters long.")
        if not re.search(r"\d", password):
            raise forms.ValidationError("Password must contain at least one digit.")
        if not re.search(r"[A-Z]", password):
            raise forms.ValidationError("Password must contain at least one uppercase letter.")
        if not re.search(r"[!@#$%^&*()_+=-]", password):
            raise forms.ValidationError("Password must contain at least one special character.")
        return password

   