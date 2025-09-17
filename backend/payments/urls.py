
from django.urls import path
from .views import stripe_webhook, create_checkout_session

urlpatterns = [
    path('stripe/webhook/', stripe_webhook, name='stripe-webhook'),
    path('stripe/create-checkout/', create_checkout_session, name='create-checkout'),
]
