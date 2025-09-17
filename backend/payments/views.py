
import stripe, logging, datetime, json, os
from django.conf import settings
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from ads.models import Ad
from .models import Payment

logger = logging.getLogger(__name__)
stripe.api_key = os.getenv('STRIPE_SECRET_KEY', settings.STRIPE_SECRET_KEY or '')

@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get("HTTP_STRIPE_SIGNATURE")
    endpoint_secret = os.getenv('STRIPE_WEBHOOK_SECRET', settings.STRIPE_WEBHOOK_SECRET or '')

    try:
        if endpoint_secret:
            event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
        else:
            event = json.loads(payload.decode('utf-8'))
    except ValueError as e:
        logger.error("Invalid payload: %s", e)
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError as e:
        logger.error("Invalid signature: %s", e)
        return HttpResponse(status=400)

    if event.get("type") == "checkout.session.completed":
        session = event["data"]["object"]
        try:
            payment_intent = session.get("payment_intent")
            ad_id = session.get("metadata", {}).get("ad_id")
            user_id = session.get("metadata", {}).get("user_id")

            payment, created = Payment.objects.get_or_create(
                stripe_payment_intent=payment_intent or session.get('id'),
                defaults={
                    "user_id": user_id,
                    "ad_id": ad_id,
                    "amount": (session.get("amount_total") or 0) / 100,
                    "success": True,
                    "metadata": session,
                },
            )

            if not created:
                payment.success = True
                payment.metadata = session
                payment.save()

            if ad_id:
                try:
                    ad = Ad.objects.get(id=ad_id)
                    ad.is_featured = True
                    ad.expires_at = (datetime.date.today() + datetime.timedelta(days=30))
                    ad.save()
                    logger.info(f"Ad {ad_id} marked as featured via Stripe payment.")
                except Ad.DoesNotExist:
                    logger.error("Ad %s not found", ad_id)

        except Exception as e:
            logger.exception('Error handling checkout.session.completed: %s', e)

    return JsonResponse({'status':'ok'})


# Create Checkout Session endpoint (simple)
from django.views.decorators.http import require_POST
from django.contrib.auth import get_user_model
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import reverse

User = get_user_model()

@csrf_exempt
@require_POST
def create_checkout_session(request):
    if not getattr(request, 'user', None) or not request.user.is_authenticated:
        return JsonResponse({'error':'Authentication required'}, status=401)

    try:
        body = json.loads(request.body.decode('utf-8') or '{}')
        ad_id = body.get('ad_id')
        price_cents = int(body.get('amount_cents', 500))  # default 5.00
        success_url = body.get('success_url') or os.getenv('FRONTEND_SUCCESS_URL', 'http://localhost:3000/payment-success')
        cancel_url = body.get('cancel_url') or os.getenv('FRONTEND_CANCEL_URL', 'http://localhost:3000/payment-cancel')
        metadata = {'ad_id': str(ad_id), 'user_id': str(request.user.id) if request.user.is_authenticated else ''}

        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{'price_data': {'currency': 'usd','product_data': {'name':'Featured Ad'}, 'unit_amount': price_cents}, 'quantity':1}],
            mode='payment',
            success_url=success_url + '?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=cancel_url,
            metadata=metadata,
        )
        return JsonResponse({'sessionId': session.id, 'url': session.url})
    except Exception as e:
        logger.exception('Error creating checkout session: %s', e)
        return JsonResponse({'error': str(e)}, status=400)
