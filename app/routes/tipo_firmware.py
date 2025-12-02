from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.tipo_firmware import TipoFirmware
from app.schemas.tipo_firmware import (
    TipoFirmwareOut
)

router = APIRouter()

#Ao chamar pelo GET sempre usar primeiro as rotas específicas (estáticas) e depois as dinâmicas, caso contrario
#ele acha que uma estática é um parâmetro dinâmico

#Esta é uma tabela lookout de referencia, asi só terá um get para consulta. Qualquer alteração será pelo adm do DB

# ---------------- GET LISTA COMPLETA ---------------- 
@router.get("/", response_model=List[TipoFirmwareOut])
def list_tipos(db: Session = Depends(get_db)):
    return db.query(TipoFirmware).all()

