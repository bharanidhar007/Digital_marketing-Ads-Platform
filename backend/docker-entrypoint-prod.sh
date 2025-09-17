#!/bin/sh
python manage.py collectstatic --noinput
python manage.py migrate --noinput
exec gunicorn project.wsgi:application -c /app/gunicorn.conf.py
