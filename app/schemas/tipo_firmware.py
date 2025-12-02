from pydantic import BaseModel, Field
from typing import Optional

class TipoFirmwareOut(BaseModel):
    id: int = Field(..., example=1)
    nome: str = Field(..., example="Program Memory")

