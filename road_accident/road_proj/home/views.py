from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect,HttpResponse
from .forms import UserInputForm
from .models import UserInput
import joblib

def index(request):
    if request.method == 'POST':
        form = UserInputForm(request.POST)
        if form.is_valid():
            user_input_instance = form.save()
            return redirect('result', UserInput_id=user_input_instance.id)
    else:
        form = UserInputForm()
    context = {
        'form': form,
    }
    return render(request, 'index.html', context)


def resultview(request, UserInput_id):
    try:
        user_input_instance = UserInput.objects.get(id=UserInput_id)
    except UserInput.DoesNotExist:
        return HttpResponse("UserInput does not exist.")
    return render(request, 'result.html', {'user_input_instance': user_input_instance})

