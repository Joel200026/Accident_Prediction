from django import forms
from .models import roads
from .models import Contact
from .models import Predictor
from .models import UserInput

class MyForm(forms.ModelForm):
     class Meta:
          model= roads
          fields=["name","username","password","again"]
          labels={"name":"name","usernname":"username","password":"password","again":"again"}

class MyContact(forms.ModelForm):
     class Meta:
          model= Contact
          fields=["name","email","message"]
          labels={"name":"name","email":"email","message":"message"}

class MyPredict(forms.ModelForm):
     class Meta:
          model= Predictor
          fields=["name","email","message"]
          labels={"name":"name","email":"email","message":"message"}


class UserLoginForm(forms.Form):
    username = forms.CharField(label='Username', max_length=100, required=True)
    password = forms.CharField(label='Password', widget=forms.PasswordInput,required=True)

class UserInputForm(forms.ModelForm):
    class Meta:
        model = UserInput
        fields = ['Junction_Control','Junction_Detail','Latitude','Light_Conditions','Longitude','Number_of_Casualties','Number_of_Vehicles','Road_Surface_Conditions','Road_Type','Speed_limit','Urban_or_Rural_Area','Weather_Conditions','Vehicle_Type']
