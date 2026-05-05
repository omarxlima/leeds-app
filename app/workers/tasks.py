from app.infra.db import SessionLocal
from app.infra.models import Lead
from app.workers.celery_app import celery_app


@celery_app.task(name="app.workers.tasks.process_lead_created")
def process_lead_created(lead_id: int) -> None:
    """Side effect after lead creation: stub classification / workflow step."""
    session = SessionLocal()
    try:
        lead = session.get(Lead, lead_id)
        if lead is None:
            return
        lead.score = min(100, lead.score + 10)
        session.commit()
    finally:
        session.close()
