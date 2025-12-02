from pydantic import BaseModel, Field
from typing import Optional, Any, List



class DispositivoOut(BaseModel):
    id: int = Field(..., example=1)

    # usa nome _tipo_id_ para refletir o model
    tipo_id: int = Field(..., description="ID do tipo do dispositivo (FK)", example=1)
    tipo_nome: Optional[str] = Field(None, description="Nome do tipo do dispositivo", example="Estação")

    tipo_id_primario: Optional[int] = None
    tipo_primario_nome: Optional[str] = None
    id_primario: Optional[str] = None

    tipo_id_secundario: Optional[int] = None
    tipo_secundario_nome: Optional[str] = None
    id_secundario: Optional[str] = None

    ativo: bool = Field(True)

    ip_1: Optional[str] = None
    ssid_ip_1: Optional[str] = None
    portas_ip_1: Optional[Any] = None

    ip_2: Optional[str] = None
    ssid_ip_2: Optional[str] = None
    portas_ip_2: Optional[Any] = None

    primeira_porta_com: Optional[Any] = None
    segunda_porta_com: Optional[Any] = None
    terceira_porta_com: Optional[Any] = None
    quarta_porta_com: Optional[Any] = None

    primeira_porta_stlink: Optional[Any] = None
    segunda_porta_stlink: Optional[Any] = None
    terceira_porta_stlink: Optional[Any] = None

    primeira_porta_jlink: Optional[Any] = None
    segunda_porta_jlink: Optional[Any] = None

    # nome calculado (não depende de relationship complexa aqui)
    @property
    def nome_dispositivo(self) -> Optional[str]:
        if self.tipo_nome and self.id_primario:
            return f"{self.tipo_nome}:{self.id_primario}"
        return self.id_primario

    class Config:
        model_config = {"from_attributes": True}


class DispositivoCreate(BaseModel):


    
    tipo_id: int = Field(..., description="ID do tipo do dispositivo", example=1)
    id_primario: str = Field(..., example="db-2-ENG-NB-ENG-07")

    tipo_id_primario: Optional[int] = None
    tipo_id_secundario: Optional[int] = None
    id_secundario: Optional[str] = None

    ativo: Optional[bool] = True

    ip_1: Optional[str] = None
    ssid_ip_1: Optional[str] = None
    portas_ip_1: Optional[Any] = None

    ip_2: Optional[str] = None
    ssid_ip_2: Optional[str] = None
    portas_ip_2: Optional[Any] = None

    primeira_porta_com: Optional[Any] = None
    segunda_porta_com: Optional[Any] = None
    terceira_porta_com: Optional[Any] = None
    quarta_porta_com: Optional[Any] = None

    primeira_porta_stlink: Optional[Any] = None
    segunda_porta_stlink: Optional[Any] = None
    terceira_porta_stlink: Optional[Any] = None

    primeira_porta_jlink: Optional[Any] = None
    segunda_porta_jlink: Optional[Any] = None


class DispositivoUpdate(BaseModel):
    tipo_id: Optional[int] = None
    id_primario: Optional[str] = None

    tipo_id_primario: Optional[int] = None
    tipo_id_secundario: Optional[int] = None
    id_secundario: Optional[str] = None

    ativo: Optional[bool] = None

    ip_1: Optional[str] = None
    ssid_ip_1: Optional[str] = None
    portas_ip_1: Optional[Any] = None

    ip_2: Optional[str] = None
    ssid_ip_2: Optional[str] = None
    portas_ip_2: Optional[Any] = None

    primeira_porta_com: Optional[Any] = None
    segunda_porta_com: Optional[Any] = None
    terceira_porta_com: Optional[Any] = None
    quarta_porta_com: Optional[Any] = None

    primeira_porta_stlink: Optional[Any] = None
    segunda_porta_stlink: Optional[Any] = None
    terceira_porta_stlink: Optional[Any] = None

    primeira_porta_jlink: Optional[Any] = None
    segunda_porta_jlink: Optional[Any] = None

    class Config:
        model_config = {"from_attributes": True}
