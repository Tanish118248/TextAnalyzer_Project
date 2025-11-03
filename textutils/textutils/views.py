# I have created this file by my own - Tanish 
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello Harry ")

def about(request):
    return HttpResponse("Hello Tanish ")

