import os

from celery import Celery

from app.config import settings

os.environ.setdefault("CELERY_BROKER_URL", settings.celery_broker_url)
os.environ.setdefault("CELERY_RESULT_BACKEND", settings.celery_result_backend)

celery_app = Celery(
    "leads",
    broker=os.environ.get("CELERY_BROKER_URL"),
    backend=os.environ.get("CELERY_RESULT_BACKEND"),
    include=["app.workers.tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)
