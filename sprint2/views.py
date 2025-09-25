# views.py (nivel proyecto)
from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, "base/home.html")

def health(request):
    return HttpResponse("OK", content_type="text/plain", status=200)
