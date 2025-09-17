from django.contrib import admin
from .models import Category, Ad, AdImage
admin.site.register(Category)
admin.site.register(Ad)
admin.site.register(AdImage)

from .models import MessageThread, Message
admin.site.register(MessageThread)
admin.site.register(Message)
