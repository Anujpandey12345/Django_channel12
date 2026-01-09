# This like a views where we know that views handdles the http request and consumers handle the ws request and this is not stateless in ws alwyas a state done

from channels.generic.websocket import AsyncWebsocketConsumer
import json

class TestConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = "test_consumer"
        self.room_group_name = "test_consumer_group"
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        # Accept the WebSocket connection
        await self.accept()
        
        # Send connection success message
        await self.send(text_data=json.dumps({'status': 'connected'}))

    async def receive(self, text_data):
        # Receive message from client
        data = json.loads(text_data)
        
        # Broadcast to group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat.message',
                'message': data.get('message', '')
            }
        )

    async def chat_message(self, event):
        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'status': 'message',
            'message': event['message']
        }))

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
