import os
import django
from channels.routing import get_default_application
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()
application = get_asgi_application()

from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from project.channels_auth import TokenAuthMiddleware
import ads.routing

application = ProtocolTypeRouter({
    "http": application,
    "websocket": TokenAuthMiddleware(
        URLRouter(
            ads.routing.websocket_urlpatterns
        )
    ),
})
