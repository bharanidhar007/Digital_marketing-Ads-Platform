from rest_framework import viewsets, permissions, filters
from .models import Ad, Category
from .serializers import AdSerializer
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend

class StandardPagination(PageNumberPagination):
    page_size = 10

class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.filter(status='active').order_by('-created_at')
    serializer_class = AdSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)
    pagination_class = StandardPagination
    filter_backends = (filters.SearchFilter, DjangoFilterBackend, filters.OrderingFilter)
    search_fields = ('title','description')
    filterset_fields = ('category','is_featured','price')
    ordering_fields = ('created_at','price')

    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)

from rest_framework import mixins
from .models import MessageThread, Message
from .serializers import MessageThreadSerializer, MessageSerializer

class MessageThreadViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = MessageThread.objects.all()
    serializer_class = MessageThreadSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return MessageThread.objects.filter(buyer=self.request.user) | MessageThread.objects.filter(ad__seller=self.request.user)

    def perform_create(self, serializer):
        serializer.save(buyer=self.request.user)

class MessageViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        msg = serializer.save(sender=self.request.user)
        try:
            # create notification for recipient
            recipient = msg.thread.ad.seller if msg.thread.ad.seller != self.request.user else msg.thread.buyer
            Notification.objects.create(user=recipient, verb='New message', data={'message_id': msg.id, 'ad_id': msg.thread.ad.id})
            # send simple email (configure EMAIL settings in prod)
            send_mail('New message on your ad', msg.content[:200], 'noreply@classifieds.local', [recipient.email])
        except Exception:
            pass

from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.conf import settings
import uuid

try:
    import boto3
except Exception:
    boto3 = None

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def presign_s3(request):
    """Return a presigned POST payload for direct upload to S3.
    Client should POST the file directly to S3 using returned data.
    """
    if not getattr(settings, 'USE_S3', False):
        return Response({'detail':'S3 not enabled'}, status=400)
    if boto3 is None:
        return Response({'detail':'boto3 not installed on server'}, status=500)
    filename = request.data.get('filename')
    if not filename:
        return Response({'detail':'filename required'}, status=400)
    key = f"media/ads/{uuid.uuid4().hex}_{filename}"
    s3_client = boto3.client('s3', aws_access_key_id=getattr(settings,'AWS_ACCESS_KEY_ID',None), aws_secret_access_key=getattr(settings,'AWS_SECRET_ACCESS_KEY',None), region_name=getattr(settings,'AWS_S3_REGION_NAME',None))
    try:
        presigned = s3_client.generate_presigned_post(Bucket=settings.AWS_STORAGE_BUCKET_NAME, Key=key, Fields={"acl":"public-read"}, Conditions=[{"acl":"public-read"}], ExpiresIn=3600)
    except Exception as e:
        return Response({'detail': str(e)}, status=500)
    return Response({'url': presigned['url'], 'fields': presigned['fields'], 'key': key})

from rest_framework.parsers import MultiPartParser, FormParser
from django.core.mail import send_mail
from notifications.models import Notification

from .serializers import AdImageCreateSerializer

class AdImageUploadView(viewsets.GenericViewSet, mixins.CreateModelMixin):
    queryset = AdImage.objects.all()
    serializer_class = AdImageCreateSerializer
    permission_classes = (permissions.IsAuthenticated,)
    parser_classes = (MultiPartParser, FormParser)

    def perform_create(self, serializer):
        # creator must be owner of ad or admin
        ad = serializer.validated_data.get('ad')
        if ad.seller != self.request.user and not self.request.user.is_staff:
            raise permissions.PermissionDenied('Not allowed to upload images for this ad')
        serializer.save()


from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.conf import settings
from ads.serializers import AdImageCreateSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def finalize_presign_upload(request):
    # client provides {'key': 'media/ads/....jpg', 'ad': ad_id}
    key = request.data.get('key')
    ad_id = request.data.get('ad')
    if not key or not ad_id:
        return Response({'detail':'key and ad required'}, status=400)
    # create AdImage pointing to the S3 key URL or to the storage path
    try:
        from .models import AdImage, Ad
        ad = Ad.objects.get(id=ad_id)
        # if using S3, the image field can be the full URL or the key; here store key as path
        from django.core.files.base import ContentFile
        # If key looks like a full URL, store it directly; otherwise store key path
        if key.startswith('http'):
            img = AdImage.objects.create(ad=ad, image=key, order=0)
        else:
            img = AdImage.objects.create(ad=ad, image=key, order=0)
        return Response({'id': img.id, 'image': str(img.image)})
    except Exception as e:
        return Response({'detail': str(e)}, status=400)
