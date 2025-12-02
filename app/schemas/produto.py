from pydantic import BaseModel, Field
from typing import Optional, List

class ProdutoBase(BaseModel):
    nome: str = Field(..., example="Senha")
    codigo: str = Field(..., example="PP001869")
    ativo: bool = True


class ProdutoCreate(ProdutoBase):
    pass


class ProdutoUpdate(BaseModel):
    nome: Optional[str] = None
    codigo: Optional[str] = None
    ativo: Optional[bool] = None

    class Config:
        from_attributes = True


class ProdutoOut(BaseModel):
    id: int
    nome: str
    codigo: str
    ativo: bool
    # lista de firmwares relacionados
    firmwares: Optional[List[int]] = None   # lista de IDs apenas

    class Config:
        from_attributes = True
