from django.shortcuts import render

from django.shortcuts import render
from django.http import HttpResponse

def members(request):
    return HttpResponse("<h3>Hello Ramen!</h3>") 