
from celery import shared_task
from .models import Ad
from django.utils import timezone

@shared_task
def expire_ads_task():
    today = timezone.now().date()
    to_expire = Ad.objects.filter(expires_at__isnull=False, expires_at__lte=today, status='active')
    for ad in to_expire:
        ad.status = 'expired'
        ad.save()
