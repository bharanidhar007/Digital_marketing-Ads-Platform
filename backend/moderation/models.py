
from django.db import models
from django.conf import settings
from ads.models import Ad

User = settings.AUTH_USER_MODEL

class Report(models.Model):
    REPORT_REASONS = [('spam','Spam'),('fraud','Fraud'),('other','Other')]
    reporter = models.ForeignKey(User, on_delete=models.CASCADE)
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='reports')
    reason = models.CharField(max_length=50, choices=REPORT_REASONS, default='other')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed = models.BooleanField(default=False)
    action_taken = models.CharField(max_length=255, blank=True, null=True)
    def __str__(self):
        return f'Report {self.id} on {self.ad}'
