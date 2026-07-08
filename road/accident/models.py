from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from sklearn.tree import DecisionTreeClassifier
import joblib
# Create your models here.
class roads(models.Model):
    name=models.CharField(max_length=255)
    username=models.CharField(max_length=255)
    password=models.CharField(max_length=255)
    again=models.CharField(max_length=255)
    last_login = models.DateTimeField(verbose_name='last login', blank=True,null=True)

class Contact(models.Model):
    name=models.CharField(max_length=255)
    email=models.EmailField()
    message=models.TextField()

class Predictor(models.Model):
    name=models.CharField(max_length=255)
    email=models.EmailField()
    message=models.TextField()


JC = (
    (0, 'Give way or uncontrolled'),
    (1, 'Auto traffic signal'),
    (2, 'missing or out of range')
)
JD = (
    (0, 'T or staggered junction'),
    (1, 'Crossroads'),
    (2, 'Not at junction or within 20 metres')
)
LC = (
    (0, 'Daylight'),
    (1, 'Darkness - lights lit')
)

RC = (
    (0, 'Dry'),
    (1, 'Wet or damp'),
    (2, 'Frost or ice'),
    (3, 'Snow'),
)
RT = (
    (0, 'One way street'),
    (1, 'Single carriageway'),
    (2, 'Dual carriageway')
)

UR = (
    (0, 'Urban'),

)
WC = (
    (0, 'Fine no high winds'),
    (1, 'Other'),
    (2, 'Raining no high winds'),
)

VT = (
    (0, 'Car'),
    (1, 'Taxi/Private hire car'),
    (2, 'Motorcycle over 500cc'),
    (3, 'Van / Goods 3.5 tonnes mgw or under'),
)


class UserInput(models.Model):
    Junction_Control = models.PositiveIntegerField(choices=JC, null=True)
    Junction_Detail = models.PositiveIntegerField(choices=JD, null=True)
    Latitude = models.FloatField(null=True) 
    Light_Conditions = models.PositiveIntegerField(choices=LC,null=True)
    Longitude = models.FloatField(null=True)
    Number_of_Casualties=models.PositiveIntegerField(null=True)
    Number_of_Vehicles=models.PositiveIntegerField(null=True)
    Road_Surface_Conditions= models.PositiveIntegerField(choices=RC, null=True)
    Road_Type= models.PositiveIntegerField(choices=RT, null=True)
    Speed_limit=models.PositiveIntegerField(null=True)
    Urban_or_Rural_Area= models.PositiveIntegerField(choices=UR, null=True)
    Weather_Conditions = models.PositiveIntegerField(choices=WC, null=True)
    Vehicle_Type=models.PositiveIntegerField(choices=VT, null=True)

    prediction = models.CharField(max_length=100, blank=True)
    date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        models = joblib.load('models/road_model1.joblib')
        self.prediction = models.predict([[self.Junction_Control, self.Junction_Detail, self.Latitude,self.Light_Conditions,self.Longitude,self.Number_of_Casualties,self.Number_of_Vehicles,self.Road_Surface_Conditions,self.Road_Type,self.Speed_limit,self.Urban_or_Rural_Area,self.Weather_Conditions,self.Vehicle_Type]])[0]
        return super().save(*args, **kwargs)

    class Meta:
        ordering = ['-date']

    #def __str__(self):
       # return self.name
    