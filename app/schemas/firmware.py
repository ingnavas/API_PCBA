from pydantic import BaseModel, Field
from typing import Optional, Any, List

# se quiser, importe DTOs dos tipos identificadores

class FirmwareOut(BaseModel):
    id: int = Field(..., example=1)

    codigo: str = Field(...,example="FW000001")

    # --- FK: tipo de firmware ---
    tipo_id: int = Field(..., description="ID do tipo de firmware (FK)", example=1)
    tipo_nome: Optional[str] = Field(
        None, description="Nome do tipo de firmware", example="Program Memory"
    )
   
    ativo: bool = Field(True)

    # --- FK: tipo de etapa ---
    etapa_id: int = Field(..., description="ID da etapa (FK)", example=1)
    etapa_nome: Optional[str] = Field(
        None, description="Nome da etapa", example="Teste"
    )

    # --- DADOS OPCIONAIS ---
    versao: Optional[str] = None
    descricao: Optional[str] = None
    path: Optional[str] = None
    circuito_integrado_1: Optional[str] = None
    circuito_integrado_2: Optional[str] = None
    gravador: Optional[str] = None
    modo_programacao: Optional[str] = None



    # --- PROPRIEDADE CALCULADA ---
    @property
    def nome_arquivo(self) -> Optional[str]:
        """
        Nome automático do arquivo de firmware.
        Exemplo: FW000001_ProgramMemory_1.2.0.hex
        """
        if self.codigo and self.tipo_nome and self.versao:
            return f"{self.codigo}_{self.tipo_nome}_{self.versao}"
        return self.codigo

    class Config:
        model_config = {"from_attributes": True}



# --------------------------------------------------------
#  SCHEMA DE CRIAÇÃO
# --------------------------------------------------------
class FirmwareCreate(BaseModel):

    codigo: str = Field(...,description="Código do firware", example="FW000001")

    # usa nome _tipo_id_ para refletir o model
    tipo_id: int = Field(..., description="ID do tipo de firmware (FK)", example=1)
    ativo: bool = Field(True)

# usa nome _tipo_id_ para refletir o model
    etapa_id: int = Field(..., description="ID da etapa (FK)", example=1)

    versao: Optional[str] = None
    descricao: Optional[str] = None
    path: Optional[str] = None
    circuito_integrado_1: Optional[str] = None
    circuito_integrado_2: Optional[str] = None
    gravador: Optional[str] = None
    modo_programacao: Optional[str] = None


# --------------------------------------------------------
#  SCHEMA DE ATUALIZAÇÃO
# --------------------------------------------------------

class FirmwareUpdate(BaseModel):
  
    codigo: Optional[str] = None

    # usa nome _tipo_id_ para refletir o mode
    tipo_id:  Optional[int] = None
    ativo:  Optional[bool] = None

# usa nome _tipo_id_ para refletir o model
    etapa_id: Optional[int] = None

    versao: Optional[str] = None
    descricao: Optional[str] = None
    path: Optional[str] = None
    circuito_integrado_1: Optional[str] = None
    circuito_integrado_2: Optional[str] = None
    gravador: Optional[str] = None
    modo_programacao: Optional[str] = None

    class Config:
        model_config = {"from_attributes": True}
