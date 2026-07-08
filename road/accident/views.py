from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User, auth
from .forms import MyForm ,UserLoginForm
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import MyContact
from .forms import MyPredict
from django.http import HttpResponse
from django.contrib.auth import authenticate,login
from django.shortcuts import render, redirect
from .forms import UserInputForm
from .models import UserInput
import joblib
import matplotlib.pyplot as plt
import io
import urllib, base64



def index(request):
    return render(request, 'home.html')

def user(request):
    return render(request, 'login.html')

def sign(request):
    if request.method == 'POST':
        form = MyForm(request.POST)
        if form.is_valid():
            form.save()
            # Process the form data
            # For example, save it to the database
    else:
        form = MyForm()
    return render(request, 'sign.html', {'form': form})

def my_cont(request):
    if request.method == 'POST':
        form = MyContact(request.POST)
        if form.is_valid():
            print(form)       
            form.save()
            # Process the form data
            # For example, save it to the database
           
    else:
        form = MyContact()
    return render(request, 'contact.html',{'form':form})



def predict(request):
    if request.method == 'POST':
        form = MyPredict(request.POST)
        if form.is_valid():
            form.save()
            # Process the form data
            # For example, save it to the database
    else:
        form = MyPredict()
    return render(request, 'predict.html', {'form': form})

def about(request):
    return render(request, 'about.html')

def out(request):
    return render(request, 'Logout.html')

def my_user(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            print(f'authenticated user={user}')
            print(f'username is {username} password is {password}')
            if user is not None:
                login(request, user)
                # Redirect to a success page
                return redirect('/index')
            else:
                # Invalid login
                messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    return render(request, 'login.html',{'form':form})


def result(request):
    if request.method== 'POST':

      form =UserInputForm(request.POST)
      if form.is_valid():
        user_input_instance = form.save()
        
        return redirect('result',UserInput_id=user_input_instance.id)
    else:
        form =UserInputForm()
        #last_row=UserInput.objects.first()
    context ={
       # 'last_row':last_row,
        'form':form,
    }
    return render(request,'index.html',context)

#def resultview(request):
   # predicted_value =UserInput.objects.all()
    #context ={
        #'predicted_value':predicted_value
    #}
    #return render(request,'result.html',context)
    

def resultview(request,UserInput_id):
    try:
        user_input_instance = UserInput.objects.get(id=UserInput_id)
    except UserInput.DoesNotExist:
        return HttpResponse("UserInput does not exist.")
    
    
    input_data = [[user_input_instance.Junction_Control,user_input_instance.Junction_Detail,user_input_instance.Latitude,user_input_instance.Light_Conditions,user_input_instance.Longitude,user_input_instance.Number_of_Casualties,user_input_instance.Number_of_Vehicles,user_input_instance.Road_Surface_Conditions,user_input_instance.Road_Type,user_input_instance.Speed_limit,user_input_instance.Urban_or_Rural_Area,user_input_instance.Weather_Conditions,user_input_instance.Vehicle_Type]]
    predictions = user_input_instance.prediction

    #added
    plt.figure(figsize=(10, 6))
    #endadd


    #Plotting the input data
    for idx, data in enumerate(input_data):
           
        if data[0]==0:
               color='red'
        elif data[0]==1:
               color='blue' 
        else:
            color='yellow'
        plt.scatter(idx, data[0], color=color) 
        if data[1]==0:
               color='red'
        elif data[1]==1:
               color='blue' 
        else:
            color='orange'
        plt.scatter(idx, data[1], color='green') 
        plt.scatter(idx, data[2], color='blue')
        if data[3]==0:
               color='red'
        else:
            color='blue' 
        plt.scatter(idx, data[3], color='brown') # Assuming height is the second feature
        plt.scatter(idx, data[4], color='red')
        plt.scatter(idx, data[5], color='black')
        plt.scatter(idx, data[6], color='green')
        if data[7]==0:
               color='red'
        elif data[7]==1:
               color='yellow' 
        elif data[7]==2:
           color='black'
        else:
            color='orange'
        plt.scatter(idx, data[7], color='green')
        if data[8]==0:
               color='red'
        elif data[8]==1:
               color='blue' 
        else:
            color='green'
        plt.scatter(idx, data[8], color='pink')
        plt.scatter(idx, data[9], color='yellow')
        plt.scatter(idx, data[10], color='green')
        if data[11]==0:
               color='green'
        elif data[11]==1:
               color='blue' 
        else:
            color='orange'
        plt.scatter(idx, data[11], color='green')
        if data[12]==0:
               color='red'
        elif data[12]==1:
               color='green' 
        elif data[12]==2:
           color='yellow'
        else:
            color='orange'
        plt.scatter(idx, data[12], color='green')

           #plt.scatter(idx, data[2], color=color)

    # Plotting the predictions
        plt.plot(predictions, color='purple', label='Prediction')
        plt.xlabel('Index')
        plt.ylabel('Value')
        plt.title('Input and Prediction Graph')
        plt.grid(True)
        plt.legend()

    # Saving the plot to a buffer
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()

    # Converting the buffer to base64 for display in HTML
    graphic = base64.b64encode(image_png)
    graphic = graphic.decode('utf-8')

    # Pass the graph as context to the template
    context = {
        'user_input_instance': user_input_instance,
        'graphic': graphic,
    }

    return render(request, 'result.html',context)