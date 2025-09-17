# Run Guide (local dev)

## Prerequisites
- Docker & docker-compose installed
- Optional: Python & Node for running services outside Docker

## Quick start (Docker)
1. Copy `.env.example` to `.env` and edit (backend/.env if preferred).
2. Start services:
   ```bash
   docker-compose up --build
   ```
3. Backend: http://localhost:8000/
   Frontend: http://localhost:3000/

## Notes
- Create Django superuser:
  ```bash
  docker-compose exec backend python manage.py createsuperuser
  ```
- Configure Stripe keys and S3 in env for production features.
- This scaffold provides the code structure and core models; extend business logic, admin and frontend pages as needed.


## Production deployment (example using docker-compose.prod.yml)

Place the `deploy/docker-compose.prod.yml` and `deploy/nginx.conf` in the repo root and run:

```
docker-compose -f deploy/docker-compose.prod.yml up --build -d
```

This will run Gunicorn for the backend and Nginx to route requests. Configure environment vars securely in your host.


## Final Setup Notes

- Configure STRIPE_SECRET_KEY and STRIPE_WEBHOOK_SECRET in your environment.
- Configure S3 creds (if using S3) and set USE_S3=True.
- To expire ads daily, add a cron calling `python manage.py expire_ads` or run Celery beat with the `expire_ads_task`.
- To enable social logins install `django-allauth` and `dj-rest-auth` and set provider client IDs.



## Social Login Setup

Install provider apps in the Django admin or via environment variables and set up OAuth client IDs/secrets for Google and Facebook. The repo uses django-allauth + dj-rest-auth endpoints at `/api/auth/allauth/` (placeholders).

## Channels / WebSocket

To run Channels locally:

```
# start redis
docker-compose up -d redis
# run worker
docker-compose exec backend python manage.py runserver
# run daphne or use ASGI server
# or use docker-compose.prod.yml with ASGI entry
```

Ensure REDIS_URL is configured.
