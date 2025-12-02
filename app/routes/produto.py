from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models.produto import Produto
from app.models.produto_firmware import ProdutoFirmware
from app.schemas.produto import ProdutoCreate, ProdutoUpdate, ProdutoOut
from app.schemas.produto_firmware import ProdutoFirmwareLink

router = APIRouter()

# --------------------------------------------------------
# LISTAR TODOS
# --------------------------------------------------------
# @router.get("/", response_model=list[ProdutoOut])
# def list_produtos(db: Session = Depends(get_db)):
#     produtos = db.query(Produto).options(
#         joinedload(Produto.firmwares)
#     ).all()

#     # transformar firmwares em lista de IDs
#     for p in produtos:
#         p.firmwares = [pf.firmware_id for pf in p.firmwares]

#     return produtos


@router.get("/")
def list_produtos(db: Session = Depends(get_db)):

    produtos = db.query(Produto).all()

    resultado = []
    for p in produtos:
        resultado.append({
            "id": p.id,
            "nome": p.nome,
            "firmwares": [assoc.firmware_id for assoc in p.firmwares_assoc]
        })

    return resultado



# --------------------------------------------------------
# CRIAR
# --------------------------------------------------------
@router.post("/", response_model=ProdutoOut)
def create_produto(payload: ProdutoCreate, db: Session = Depends(get_db)):
    novo = Produto(**payload.dict())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    novo.firmwares = []
    return novo


# --------------------------------------------------------
# DETALHAR POR ID
# --------------------------------------------------------
@router.get("/{produto_id}", response_model=ProdutoOut)
def get_produto(produto_id: int, db: Session = Depends(get_db)):
    produto = db.query(Produto).options(
        joinedload(Produto.firmwares)
    ).filter(Produto.id == produto_id).first()

    if not produto:
        raise HTTPException(404, "Produto não encontrado")

    produto.firmwares = [pf.firmware_id for pf in produto.firmwares]
    return produto


# --------------------------------------------------------
# ATUALIZAR
# --------------------------------------------------------
@router.patch("/{produto_id}", response_model=ProdutoOut)
def update_produto(produto_id: int, payload: ProdutoUpdate, db: Session = Depends(get_db)):
    produto = db.query(Produto).filter(Produto.id == produto_id).first()

    if not produto:
        raise HTTPException(404, "Produto não encontrado")

    for campo, valor in payload.dict(exclude_unset=True).items():
        setattr(produto, campo, valor)

    db.commit()
    db.refresh(produto)

    produto.firmwares = [pf.firmware_id for pf in produto.firmwares]
    return produto


# --------------------------------------------------------
# DELETAR
# --------------------------------------------------------
@router.delete("/{produto_id}")
def delete_produto(produto_id: int, db: Session = Depends(get_db)):
    produto = db.query(Produto).filter(Produto.id == produto_id).first()

    if not produto:
        raise HTTPException(404, "Produto não encontrado")

    db.delete(produto)
    db.commit()
    return {"message": "Produto removido com sucesso"}


# --------------------------------------------------------
# VINCULAR FIRMWARE ⇄ PRODUTO
# --------------------------------------------------------
@router.post("/vincular")
def vincular_firmware(data: ProdutoFirmwareLink, db: Session = Depends(get_db)):
    existente = (
        db.query(ProdutoFirmware)
        .filter(
            ProdutoFirmware.produto_id == data.produto_id,
            ProdutoFirmware.firmware_id == data.firmware_id
        )
        .first()
    )

    if existente:
        raise HTTPException(400, "Este firmware já está vinculado ao produto")

    link = ProdutoFirmware(**data.dict())
    db.add(link)
    db.commit()
    return {"message": "Vínculo criado com sucesso"}


# --------------------------------------------------------
# DESVINCULAR FIRMWARE ⇄ PRODUTO
# --------------------------------------------------------
@router.post("/desvincular")
def desvincular_firmware(data: ProdutoFirmwareLink, db: Session = Depends(get_db)):
    existente = (
        db.query(ProdutoFirmware)
        .filter(
            ProdutoFirmware.produto_id == data.produto_id,
            ProdutoFirmware.firmware_id == data.firmware_id
        )
        .first()
    )

    if not existente:
        raise HTTPException(404, "Vínculo não encontrado")

    db.delete(existente)
    db.commit()
    return {"message": "Vínculo removido com sucesso"}
