from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Course

class CourseForm(forms.ModelForm): 
    class Meta:    #to specify which model and fields to use in the form
        model = Course  
        fields = ['title', 'description', 'category', 'instructor']

        #to creat a form base on model that it called modelform that make the form base on model 
        #like input,validation and so onnnnn....


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']