from django.urls import path
from .import views
from.views import my_user
from.views import predict


urlpatterns=[
path('',views.index,name='home'),
path('login/',views.my_user,name='login'),
path('sign/',views.sign,name='sign'),
path('Contact/',views.my_cont,name='Contact'),
path('predict/',views.predict,name='predict'),
path('about/',views.about,name='about'),
path('logout/',views.out,name='logout'),
path('index/',views.result,name='index'),
path('result/<int:UserInput_id>/',views.resultview,name='result'),
]