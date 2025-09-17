import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model

from .models import Message, MessageThread

User = get_user_model()

class ThreadConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.thread_id = self.scope['url_route']['kwargs']['thread_id']
        self.group_name = f'thread_{self.thread_id}'
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data.get('message')
        user_id = self.scope.get('user').id if self.scope.get('user') and self.scope.get('user').is_authenticated else None
        if not message or not user_id:
            return
        # save message
        msg = await database_sync_to_async(self.create_message)(user_id, message)
        out = {'id': msg.id, 'sender': str(msg.sender), 'content': msg.content, 'created_at': msg.created_at.isoformat()}
        await self.channel_layer.group_send(self.group_name, {'type': 'chat.message', 'message': out})

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event['message']))

    def create_message(self, user_id, content):
        try:
            user = User.objects.get(id=user_id)
            thread = MessageThread.objects.get(id=self.thread_id)
            msg = Message.objects.create(thread=thread, sender=user, content=content)
            return msg
        except Exception as e:
            return None
