from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("Hello, world! This is the index view of the hello app.")   


def brian(request):
    return HttpResponse("Hello, Brian! This is the Brian view of the hello app.")




























