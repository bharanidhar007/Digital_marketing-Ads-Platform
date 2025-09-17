FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt
COPY . /app/
RUN adduser --disabled-password appuser || true
USER appuser
CMD ["/bin/sh", "/app/docker-entrypoint-prod.sh"]
