from django.test import TestCase
from django.contrib.auth import get_user_model
from ads.models import Category, Ad, MessageThread, Message

User = get_user_model()

class MessagingTest(TestCase):
    def setUp(self):
        self.seller = User.objects.create_user(username='seller', password='pass')
        self.buyer = User.objects.create_user(username='buyer', password='pass')
        self.cat = Category.objects.create(name='Electronics', slug='electronics')
        self.ad = Ad.objects.create(seller=self.seller, title='Phone', description='Smart', category=self.cat, price=200)

    def test_thread_and_message(self):
        thread = MessageThread.objects.create(ad=self.ad, buyer=self.buyer)
        msg = Message.objects.create(thread=thread, sender=self.buyer, content='Is this available?')
        self.assertEqual(thread.messages.count(), 1)
        self.assertEqual(msg.content, 'Is this available?')
