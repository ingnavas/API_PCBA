from fastapi import APIRouter, HTTPException,Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.dispositivo import Dispositivo
from app.models.tipo_dispositivo import TipoDispositivo 
from app.schemas.tipo_dispositivo import (
    TipoDispositivoOut, 
    TipoDispositivoCreate, 
    TipoDispositivoUpdate
)

router = APIRouter()

#Ao chamar pelo GET sempre usar primeiro as rotas específicas (estáticas) e depois as dinâmicas, caso contrario
#ele acha que uma estática é um parâmetro dinâmico


# ---------------- GET LISTA COMPLETA ---------------- 
@router.get("/", response_model=List[TipoDispositivoOut])
def list_tipos(db: Session = Depends(get_db)):
    return db.query(TipoDispositivo).all()



# ---------------- GET PRIMEIRO ----------------
@router.get("/primeiro", response_model=TipoDispositivoOut)
def get_primeiro_tipo(db: Session = Depends(get_db)):
    tipo = db.query(TipoDispositivo).first()
    if not tipo:
        raise HTTPException(status_code=404, detail="Nenhum tipo encontrado")
    return tipo

# ---------------- GET LISTA POR FILTRO (CONTEM) ----------------
@router.get("/por-nome/{nome}", response_model=List[TipoDispositivoOut])
def get_tipo_por_nome(nome: str, db: Session = Depends(get_db)):
    tipo = (
        db.query(TipoDispositivo)
        .filter(TipoDispositivo.nome.ilike(f"%{nome}%"))
        .all()
    )
    if not tipo:
        raise HTTPException(status_code=404, detail="Tipo não encontrado")
    return tipo

# ---------------- GET POR ID ----------------
@router.get("/{tipo_id}", response_model=TipoDispositivoOut)
def get_tipo(tipo_id: int, db: Session = Depends(get_db)):
    tipo = db.query(TipoDispositivo).get(tipo_id)
    if not tipo:
        raise HTTPException(status_code=404, detail="Tipo de dispositivo não encontrado")
    return tipo

# ---------------- CRIAR ------------------ 
@router.post("/", response_model=TipoDispositivoOut)
def create_tipo(tipo: TipoDispositivoCreate, db: Session = Depends(get_db)):
    novo = TipoDispositivo(nome=tipo.nome)
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

# ---------------- ATUALIZAR ------------------ 
@router.patch("/{id}", response_model=TipoDispositivoOut)
def update_tipo(id: int, tipo_update: TipoDispositivoUpdate, db: Session = Depends(get_db)):
    obj = db.query(TipoDispositivo).filter(TipoDispositivo.id == id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="TipoDispositivo não encontrado")
    if tipo_update.nome is not None:
        obj.nome = tipo_update.nome
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{tipo_id}")
def delete_tipo_dispositivo(tipo_id: int, db: Session = Depends(get_db)):
    tipo = db.query(TipoDispositivo).filter(TipoDispositivo.id == tipo_id).first()

    if not tipo:
        raise HTTPException(status_code=404, detail="Tipo de dispositivo não encontrado")

    # Antes de deletar, verificar se existe relação
    dispositivos_rel = (
        db.query(Dispositivo)
        .filter(Dispositivo.tipo_id == tipo_id)
        .count()
    )

    if dispositivos_rel > 0:
        raise HTTPException(
            status_code=400,
            detail="Não é possível deletar: existem dispositivos vinculados"
        )

    db.delete(tipo)
    db.commit()

    return {"detail": "Tipo de dispositivo deletado com sucesso"}
