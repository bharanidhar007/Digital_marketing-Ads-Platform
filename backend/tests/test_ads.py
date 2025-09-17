from django.test import TestCase
from django.contrib.auth import get_user_model
from ads.models import Category, Ad

User = get_user_model()

class AdModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='u1', password='pass')
        self.cat = Category.objects.create(name='Cars', slug='cars')

    def test_create_ad(self):
        ad = Ad.objects.create(seller=self.user, title='Test Car', description='Nice', category=self.cat, price=1000)
        self.assertEqual(ad.title, 'Test Car')
        self.assertEqual(str(ad), 'Test Car')
