from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app.infra.db import get_db, init_db
from app.infra.models import Lead
from app.schemas.lead import CreateLeadIn, LeadOut
from app.services.leads import DuplicateLeadError, create_lead
from app.workers.tasks import process_lead_created


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Lead Automation Platform", lifespan=lifespan)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/leads", response_model=LeadOut, status_code=status.HTTP_201_CREATED)
def post_lead(payload: CreateLeadIn, db: Session = Depends(get_db)) -> Lead:
    try:
        lead = create_lead(db, nome=payload.nome, telefone=payload.telefone, origem=payload.origem)
    except DuplicateLeadError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Lead with this phone already exists",
        ) from None
    process_lead_created.delay(lead.id)
    return lead
