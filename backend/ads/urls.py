from rest_framework.routers import DefaultRouter
from .views import AdViewSet
from django.urls import path, include

router = DefaultRouter()
router.register('ads', AdViewSet, basename='ads')
router.register('threads', MessageThreadViewSet, basename='threads')
router.register('messages', MessageViewSet, basename='messages')
router.register('images', AdImageUploadView, basename='images')

from django.urls import path
from .views import presign_s3

urlpatterns += [
    path('s3/presign/', presign_s3, name='presign-s3'),
    path('s3/finalize/', finalize_presign_upload, name='presign-finalize'),
]


urlpatterns = [
    path('', include(router.urls)),
]
