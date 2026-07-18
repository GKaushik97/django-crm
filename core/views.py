from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse("Hello world")
def home_template(request):
    return render(request, 'home.html')
# Create your views here.
