from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.tipo_etapa import TipoEtapa
from app.schemas.tipo_etapa import (
    TipoEtapaOut, 
)

router = APIRouter()

#Ao chamar pelo GET sempre usar primeiro as rotas específicas (estáticas) e depois as dinâmicas, caso contrario
#ele acha que uma estática é um parâmetro dinâmico

#Esta é uma tabela lookout de referencia, asi só terá um get para consulta. Qualquer alteração será pelo adm do DB

# ---------------- GET LISTA COMPLETA ---------------- 
@router.get("/", response_model=List[TipoEtapaOut])
def list_tipos(db: Session = Depends(get_db)):
    return db.query(TipoEtapa).all()

