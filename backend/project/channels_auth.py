from urllib.parse import parse_qs
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import UntypedToken
from django.conf import settings
from django.contrib.auth.models import AnonymousUser
from jwt import decode as jwt_decode, InvalidTokenError

User = get_user_model()

@database_sync_to_async
def get_user_from_token(token):
    try:
        # validate token without secret to extract user id using simplejwt's UntypedToken
        UntypedToken(token)
        # decode token to get user id
        decoded = jwt_decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        user_id = decoded.get('user_id') or decoded.get('user_id') or decoded.get('user_id') or decoded.get('user_id')
        if not user_id:
            return None
        return User.objects.get(id=user_id)
    except Exception:
        return None

class TokenAuthMiddleware:
    """Custom token auth middleware for Channels 3"""
    def __init__(self, inner):
        self.inner = inner

    def __call__(self, scope):
        return TokenAuthMiddlewareInstance(scope, self.inner)

class TokenAuthMiddlewareInstance:
    def __init__(self, scope, inner):
        self.scope = dict(scope)
        self.inner = inner

    async def __call__(self, receive, send):
        query_string = self.scope.get('query_string', b'').decode()
        qs = parse_qs(query_string)
        token = None
        if 'token' in qs:
            token = qs.get('token')[0]
        user = await get_user_from_token(token) if token else None
        self.scope['user'] = user or AnonymousUser()
        inner = self.inner(self.scope)
        return await inner(receive, send)
