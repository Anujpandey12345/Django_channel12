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


    for i in range(1, 10):
        channel_layer = get_channel_layer()
        data = {'count': i}
        async_to_sync(channel_layer.group_send)(
            'test_consumer_group', {
                'type' : 'send_notification',
                'value': json.dumps(data)
            }
        )

        time.sleep(1)
    return render(request, 'home.html')






def generate_student_data(request):
    total = request.GET.get('total')
    CreateStudentsThread(int(total)).start()
    return JsonResponse({'status': 200})