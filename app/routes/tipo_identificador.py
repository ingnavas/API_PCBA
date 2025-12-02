from fastapi import APIRouter, HTTPException,Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.dispositivo import Dispositivo
from app.models.tipo_identificador import TipoIdentificador
from app.schemas.tipo_identificador import (
    TipoIdentificadorOut,
    TipoIdentificadorCreate,
    TipoIdentificadorUpdate
)





router = APIRouter()

# ---------------- GET LISTA COMPLETA ---------------- 
@router.get("/", response_model=List[TipoIdentificadorOut])
def list_tipos(db: Session = Depends(get_db)):
    return db.query(TipoIdentificador).all()



# ---------------- GET PRIMEIRO ----------------
@router.get("/primeiro", response_model=TipoIdentificadorOut)
def get_primeiro_tipo(db: Session = Depends(get_db)):
    tipo = db.query(TipoIdentificador).first()
    if not tipo:
        raise HTTPException(status_code=404, detail="Nenhum tipo encontrado")
    return tipo

# ---------------- GET LISTA POR FILTRO (CONTEM) ----------------
@router.get("/por-nome/{nome}", response_model=List[TipoIdentificadorOut])
def get_tipo_por_nome(nome: str, db: Session = Depends(get_db)):
    tipo = (
        db.query(TipoIdentificador)
        .filter(TipoIdentificador.nome_tipo_id.ilike(f"%{nome}%"))
        .all()
    )
    if not tipo:
        raise HTTPException(status_code=404, detail="Tipo não encontrado")
    return tipo

# ---------------- GET POR ID ----------------
@router.get("/{tipo_id}", response_model=TipoIdentificadorOut)
def get_tipo(tipo_id: int, db: Session = Depends(get_db)):
    tipo = db.query(TipoIdentificador).get(tipo_id)
    if not tipo:
        raise HTTPException(status_code=404, detail="Tipo de dispositivo não encontrado")
    return tipo





# ---------------- CRIAR ------------------   
@router.post("/", response_model=TipoIdentificadorOut)
def create_tipo(data: TipoIdentificadorCreate, db: Session = Depends(get_db)):
    obj = TipoIdentificador(nome_tipo_id=data.nome_tipo_id)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# ---------------- ATUALIZAR --------------
@router.patch("/{id}", response_model=TipoIdentificadorOut)
def update_tipo(id: int, data: TipoIdentificadorUpdate, db: Session = Depends(get_db)):
    obj = db.query(TipoIdentificador).filter(TipoIdentificador.id == id).first()

    if not obj:
        raise HTTPException(404, "TipoIdentificador não encontrado")

    if data.nome_tipo_id is not None:
        obj.nome_tipo_id = data.nome_tipo_id

    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{ident_id}")
def delete_tipo_identificador(ident_id: int, db: Session = Depends(get_db)):
    tipo = db.query(TipoIdentificador).filter(TipoIdentificador.id == ident_id).first()

    if not tipo:
        raise HTTPException(status_code=404, detail="Tipo de identificador não encontrado")

    # Verifica FK no dispositivo
    usados = db.query(Dispositivo).filter(Dispositivo.tipo_identificador_id == ident_id).count()
    if usados > 0:
        raise HTTPException(
            status_code=400,
            detail="Não é possível deletar: existem dispositivos vinculados"
        )

    db.delete(tipo)
    db.commit()

    return {"detail": "Tipo de identificador deletado com sucesso"}
