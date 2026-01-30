from django.shortcuts import render, HttpResponse
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import json
import time
import requests
from django.http import  JsonResponse
from .thread import CreateStudentsThread
# Create your views here.

def index(request):
    CreateStudentsThread(10).start()  # Start creating 10 students
    return render(request, 'home.html')






def generate_student_data(request):
    total = request.GET.get('total')
    CreateStudentsThread(int(total)).start()
    return JsonResponse({'status': 200})