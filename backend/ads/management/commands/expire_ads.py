
from django.core.management.base import BaseCommand
from ads.models import Ad
from django.utils import timezone
from notifications.models import Notification

class Command(BaseCommand):
    help = 'Expire ads where expires_at <= today'

    def handle(self, *args, **kwargs):
        today = timezone.now().date()
        to_expire = Ad.objects.filter(expires_at__isnull=False, expires_at__lte=today, status='active')
        count = to_expire.count()
        for ad in to_expire:
            ad.status = 'expired'
            ad.save()
            # notify seller
            try:
                Notification.objects.create(user=ad.seller, verb='Ad expired', data={'ad_id': ad.id})
            except Exception:
                pass
        self.stdout.write(self.style.SUCCESS(f'Expired {count} ads.'))
