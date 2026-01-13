import os
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.core.asgi import get_asgi_application
from django.urls import path
from web.consumers import TestConsumer

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "channel.settings")

# Initialize Django
django_asgi_app = get_asgi_application()

websocket_urlpatterns = [
    path('ws/test/', TestConsumer.as_asgi()),
]


application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(
        URLRouter(
            websocket_urlpatterns
        )
    ),
})


