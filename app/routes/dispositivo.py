from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session, joinedload
from typing import List
from app.database import get_db
from app.models.dispositivo import Dispositivo 
from app.models.tipo_dispositivo import TipoDispositivo
from app.schemas.dispositivo import (
    DispositivoOut, 
    DispositivoCreate, 
    DispositivoUpdate
)

router = APIRouter()


@router.get("/", response_model=List[DispositivoOut])
def list_dispositivos(db: Session = Depends(get_db)):
    dispositivos = (
        db.query(Dispositivo)
        .options(joinedload(Dispositivo.tipo))  # carrega relação tipo
        .all()
    )

    # Mapear tipo.nome para tipo_nome antes de retornar (opcional, mas garante campo)
    for d in dispositivos:
        # se o objeto ORM tem atributo tipo (relationship), atribuímos um atributo dinâmico
        # Obs: Pydantic orm_mode irá ler d.tipo.nome se você transformar schema para esperar nested object.
        # Aqui atribuimos um atributo para o pydantic capturar via from_attributes / orm_mode
        #setattr(d, "tipo_nome", d.tipo.nome if getattr(d, "tipo", None) else None)

        setattr(d, "tipo_nome", d.tipo.nome if d.tipo else None)
        setattr(d, "tipo_primario_nome", d.tipo_primario.nome_tipo_id if d.tipo_primario else None)
        setattr(d, "tipo_secundario_nome", d.tipo_secundario.nome_tipo_id if d.tipo_secundario else None)


    return dispositivos


@router.get("/buscar-por-tipo/{nome}", response_model=List[DispositivoOut])
def buscar_por_tipo(nome: str, db: Session = Depends(get_db)):
    dispositivos = (
        db.query(Dispositivo)
        .join(Dispositivo.tipo)  # join com TipoDispositivo
        .filter(TipoDispositivo.nome.ilike(f"%{nome}%"))
        .options(joinedload(Dispositivo.tipo))
        .all()
    )

    for d in dispositivos:
        setattr(d, "tipo_nome", d.tipo.nome if d.tipo else None)
        setattr(d, "tipo_primario_nome", d.tipo_primario.nome_tipo_id if d.tipo_primario else None)
        setattr(d, "tipo_secundario_nome", d.tipo_secundario.nome_tipo_id if d.tipo_secundario else None)

    return dispositivos

@router.get("/buscar-por-id-primario/{texto}", response_model=List[DispositivoOut])
def buscar_por_id_primario(texto: str, db: Session = Depends(get_db)):
    dispositivos = (
        db.query(Dispositivo)
        .filter(Dispositivo.id_primario.ilike(f"%{texto}%"))
        .options(joinedload(Dispositivo.tipo))
        .all()
    )

    for d in dispositivos:
        setattr(d, "tipo_nome", d.tipo.nome if d.tipo else None)
        setattr(d, "tipo_primario_nome", d.tipo_primario.nome_tipo_id if d.tipo_primario else None)
        setattr(d, "tipo_secundario_nome", d.tipo_secundario.nome_tipo_id if d.tipo_secundario else None)

    return dispositivos

# ---------------- GET POR ID ----------------
@router.get("/{id}", response_model=DispositivoOut)
def get_dispositivo(id: int, db: Session = Depends(get_db)):
    dispositivo = (
        db.query(Dispositivo)
        .options(joinedload(Dispositivo.tipo))
        .filter(Dispositivo.id == id)
        .first()
    )

    if not dispositivo:
        raise HTTPException(status_code=404, detail="Dispositivo não encontrado")

    #setattr(dispositivo, "tipo_nome", dispositivo.tipo.nome if dispositivo.tipo else None)
    setattr(dispositivo, "tipo_nome", dispositivo.tipo.nome if dispositivo.tipo else None)
    setattr(dispositivo, "tipo_primario_nome", dispositivo.tipo_primario.nome_tipo_id if dispositivo.tipo_primario else None)
    setattr(dispositivo, "tipo_secundario_nome", dispositivo.tipo_secundario.nome_tipo_id if dispositivo.tipo_secundario else None)

    return dispositivo



@router.post("/", response_model=DispositivoOut)
def create_device(device: DispositivoCreate, db: Session = Depends(get_db)):
    # valida FK: tipo_id
    tipo = db.query(TipoDispositivo).filter(TipoDispositivo.id == device.tipo_id).first()
    if not tipo:
        raise HTTPException(status_code=400, detail="Tipo do dispositivo não existe")

    novo = Dispositivo(**device.dict())
    db.add(novo)
    db.commit()
    db.refresh(novo)

    # carregar nome do tipo para retorno
    setattr(novo, "tipo_nome", tipo.nome)

    return novo


@router.patch("/{id}", response_model=DispositivoOut)
def update_device(id: int, device_update: DispositivoUpdate, db: Session = Depends(get_db)):
    disp = db.query(Dispositivo).filter(Dispositivo.id == id).first()
    if not disp:
        raise HTTPException(status_code=404, detail="Dispositivo não encontrado")

    for field, value in device_update.dict(exclude_unset=True).items():
        setattr(disp, field, value)

    db.commit()
    db.refresh(disp)

    # garantir tipo_nome se relationship estiver presente
    tipo_obj = db.query(TipoDispositivo).filter(TipoDispositivo.id == disp.tipo_id).first()
    setattr(disp, "tipo_nome", tipo_obj.nome if tipo_obj else None)

    return disp

@router.delete("/{dispositivo_id}")
def delete_dispositivo(dispositivo_id: int, db: Session = Depends(get_db)):
    dispositivo = db.query(Dispositivo).filter(Dispositivo.id == dispositivo_id).first()

    if not dispositivo:
        raise HTTPException(status_code=404, detail="Dispositivo não encontrado")

    db.delete(dispositivo)
    db.commit()

    return {"detail": "Dispositivo deletado com sucesso"}
