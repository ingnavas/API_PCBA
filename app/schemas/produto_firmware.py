from pydantic import BaseModel, Field

class ProdutoFirmwareLink(BaseModel):
    produto_id: int = Field(..., example=1)
    firmware_id: int = Field(..., example=2)

    class Config:
        from_attributes = True
