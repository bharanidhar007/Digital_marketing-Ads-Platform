Production-ready package notes
==============================

This package has been prepared with production configuration scaffolding. You still must provide secrets and perform hosting steps.

Steps to deploy:
1. Copy ENV_PROD_EXAMPLE to your host as .env and fill values (DJANGO_SECRET_KEY, DB credentials, STRIPE keys, etc.)
2. Ensure DNS for your domain points to the host and ports 80/443 are open.
3. Run: docker-compose -f deploy/docker-compose.prod.yml up --build -d
4. Obtain SSL certificates (Certbot) and place them per nginx.conf or use a reverse proxy (Cloudflare, AWS ALB).
5. Monitor logs: docker logs -f <service>

Important: Provide SENTRY_DSN, STRIPE keys, and AWS keys if enabling S3. Configure SOCIAL auth provider credentials via django admin or env.
