from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session, joinedload
from typing import List
from app.database import get_db
from app.models.firmware import Firmware 
from app.schemas.produto import ProdutoOut
from app.schemas.firmware import (
    FirmwareOut,
    FirmwareCreate,
    FirmwareUpdate
)


router = APIRouter()


# -----------------------------------------------------------------------------
# GET LISTA COMPLETA
# -----------------------------------------------------------------------------
@router.get("/", response_model=List[FirmwareOut])
def list_firmwares(db: Session = Depends(get_db)):
    firmwares = (
        db.query(Firmware)
        .options(
            joinedload(Firmware.tipo),
            joinedload(Firmware.etapa),
        )
        .all()
    )

    # inserir atributos calculados (tipo_nome, etapa_nome)
    for fw in firmwares:
        setattr(fw, "tipo_nome", fw.tipo.nome if fw.tipo else None)
        setattr(fw, "etapa_nome", fw.etapa.nome if fw.etapa else None)

    return firmwares


# -----------------------------------------------------------------------------
# GET POR ID
# -----------------------------------------------------------------------------
@router.get("/{firmware_id}", response_model=FirmwareOut)
def get_firmware(firmware_id: int, db: Session = Depends(get_db)):
    fw = (
        db.query(Firmware)
        .options(
            joinedload(Firmware.tipo),
            joinedload(Firmware.etapa),
        )
        .filter(Firmware.id == firmware_id)
        .first()
    )

    if not fw:
        raise HTTPException(status_code=404, detail="Firmware não encontrado")

    setattr(fw, "tipo_nome", fw.tipo.nome if fw.tipo else None)
    setattr(fw, "etapa_nome", fw.etapa.nome if fw.etapa else None)

    return fw


# -----------------------------------------------------------------------------
# GET POR CÓDIGO (filtro)
# -----------------------------------------------------------------------------
@router.get("/buscar-codigo/{codigo}", response_model=List[FirmwareOut])
def search_firmware_codigo(codigo: str, db: Session = Depends(get_db)):
    firmwares = (
        db.query(Firmware)
        .options(
            joinedload(Firmware.tipo),
            joinedload(Firmware.etapa),
        )
        .filter(Firmware.codigo.ilike(f"%{codigo}%"))
        .all()
    )

    for fw in firmwares:
        setattr(fw, "tipo_nome", fw.tipo.nome if fw.tipo else None)
        setattr(fw, "etapa_nome", fw.etapa.nome if fw.etapa else None)

    return firmwares


# -------------------------------------------------------------------
# GET /firmwares/{id}/produtos
# Lista todos os produtos vinculados a um firmware específico
# -------------------------------------------------------------------
@router.get("/{id}/produtos")
def listar_produtos_por_firmware(id: int, db: Session = Depends(get_db)):
    firmware = db.query(Firmware).filter(Firmware.id == id).first()

    if not firmware:
        raise HTTPException(404, "Firmware não encontrado")

    return {
        "id": firmware.id,
        "versao": firmware.versao,
        "produtos": [
            {
                "id": assoc.produto.id,
                "nome": assoc.produto.nome
            }
            for assoc in firmware.produtos_assoc
        ]
    }




# -----------------------------------------------------------------------------
# POST - CRIAR
# -----------------------------------------------------------------------------
@router.post("/", response_model=FirmwareOut)
def create_firmware(data: FirmwareCreate, db: Session = Depends(get_db)):
    fw = Firmware(**data.dict())
    db.add(fw)
    db.commit()
    db.refresh(fw)

    setattr(fw, "tipo_nome", fw.tipo.nome if fw.tipo else None)
    setattr(fw, "etapa_nome", fw.etapa.nome if fw.etapa else None)

    return fw


# -----------------------------------------------------------------------------
# PUT/PATCH - ATUALIZAR
# -----------------------------------------------------------------------------
@router.patch("/{firmware_id}", response_model=FirmwareOut)
def update_firmware(firmware_id: int, data: FirmwareUpdate, db: Session = Depends(get_db)):
    fw = db.query(Firmware).filter(Firmware.id == firmware_id).first()
    if not fw:
        raise HTTPException(status_code=404, detail="Firmware não encontrado")

    for field, value in data.dict(exclude_unset=True).items():
        setattr(fw, field, value)

    db.commit()
    db.refresh(fw)

    setattr(fw, "tipo_nome", fw.tipo.nome if fw.tipo else None)
    setattr(fw, "etapa_nome", fw.etapa.nome if fw.etapa else None)

    return fw


# -----------------------------------------------------------------------------
# DELETE
# -----------------------------------------------------------------------------
@router.delete("/{firmware_id}")
def delete_firmware(firmware_id: int, db: Session = Depends(get_db)):
    fw = db.query(Firmware).filter(Firmware.id == firmware_id).first()
    if not fw:
        raise HTTPException(status_code=404, detail="Firmware não encontrado")

    db.delete(fw)
    db.commit()

    return {"detail": "Firmware removido com sucesso"}
