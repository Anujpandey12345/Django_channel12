import threading
import random

from faker import Faker
import json
from django.db import transaction
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import time
from .models import Students


fake = Faker()


class CreateStudentsThread(threading.Thread):

    def __init__(self, total):
        self.total = total
        super().__init__()

    def run(self):
        try:
            print("Thread execution started")

            channel_layer = get_channel_layer()
            current_total = 0

            for i in range(self.total):
                current_total += 1

                # DB write (safe inside thread)
                student_obj = Students.objects.create(
                    student_name=fake.name(),
                    student_email=fake.email(),
                    address=fake.address(),
                    age=random.randint(10, 50)
                )
                channel_layer = get_channel_layer()
                data = {'current_total': current_total, 'total': self.total, 'student_name': student_obj.student_name, 'student_email': student_obj.student_email, 'address': student_obj.address, 'age': student_obj.age}
                print(data)
                async_to_sync(channel_layer.group_send)(
                    'test_consumer_group', {
                        'type' : 'send_notification',
                        'value': json.dumps(data)
                    }
                )


                # Send real-time progress via Django Channels
                async_to_sync(channel_layer.group_send)(
                    "students_group",
                    {
                        "type": "send_progress",
                        "message": {
                            "current": current_total,
                            "total": self.total
                        }
                    }
                )
                # time.sleep(1)

            print("Thread execution completed")

        except Exception as e:
            print("Thread Error:", e)
