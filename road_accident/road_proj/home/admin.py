from django.contrib import admin
from .models import UserInput
# Register your models here.
class UserInputAdmin(admin.ModelAdmin):
    list_display=('Junction_Control','Junction_Detail','Latitude','Light_Conditions','Longitude','Number_of_Casualties','Number_of_Vehicles','Road_Surface_Conditions','Road_Type','Speed_limit','Urban_or_Rural_Area','Weather_Conditions','Vehicle_Type','prediction')
admin.site.register(UserInput,UserInputAdmin)