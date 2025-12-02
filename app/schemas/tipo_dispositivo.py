from pydantic import BaseModel, Field
from typing import Optional

class TipoDispositivoOut(BaseModel):
    id: int = Field(..., example=1)
    nome: str = Field(..., example="Estação")

class TipoDispositivoCreate(BaseModel):
    nome: str = Field(..., example="Estação")

class TipoDispositivoUpdate(BaseModel):
    nome: Optional[str] = None
