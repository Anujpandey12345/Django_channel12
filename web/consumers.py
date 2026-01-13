from channels.generic.websocket import AsyncWebsocketConsumer
import json
from channels.generic.websocket import AsyncJsonWebsocketConsumer

class TestConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.room_name = "test_consumer"
        self.room_group_name = "test_consumer_group"
        # Join room group ✅
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        # Accept WebSocket connection ✅
        await self.accept()

        # Send connection success message ✅
        await self.send(text_data=json.dumps({
            'status': 'connected from Django channel'
        }))


    async def receive(self, text_data):
        print(text_data)
        await self.send(text_data=json.dumps({
            'status': 'We have got your Data'
        }))
    async def disconnect(self, *args, **kwargs):
        print("Dis connected")



    async def send_notification(self, event):
        print("Send Notification")
        data = json.loads(event.get('value'))
        await self.send(text_data=json.dumps({
            'Payload': data
        }))
        print("Send Notification")