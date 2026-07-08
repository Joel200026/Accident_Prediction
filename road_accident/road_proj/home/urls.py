from django.urls import path
from . import views 

urlpatterns = [
    path('index/', views.index, name='index'),
    path('result/<int:UserInput_id>/', views.resultview, name='result'),
]
