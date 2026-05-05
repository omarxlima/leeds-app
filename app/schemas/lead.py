from pydantic import BaseModel, ConfigDict, Field


class CreateLeadIn(BaseModel):
    nome: str = Field(..., min_length=1, max_length=255)
    telefone: str = Field(..., min_length=1, max_length=64)
    origem: str = Field(..., min_length=1, max_length=128)


class LeadOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    telefone: str
    origem: str
    status: str
    score: int
