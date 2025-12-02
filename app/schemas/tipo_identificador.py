from pydantic import BaseModel, Field
from typing import Optional
class TipoIdentificadorOut(BaseModel):
    id: int = Field(..., example=1)
    nome_tipo_id: str = Field(..., example="MAC")

class TipoIdentificadorCreate(BaseModel):
    nome_tipo_id: str = Field(..., example="MAC")

class TipoIdentificadorUpdate(BaseModel):
    nome_tipo_id: Optional[str] = None