from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.infra.models import Lead


class DuplicateLeadError(Exception):
    pass


def create_lead(db: Session, *, nome: str, telefone: str, origem: str) -> Lead:
    lead = Lead(nome=nome, telefone=telefone, origem=origem)
    db.add(lead)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise DuplicateLeadError from None
    db.refresh(lead)
    return lead
