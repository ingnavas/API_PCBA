from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, Text, Boolean, ForeignKey, Table, Column
from app.database import Base




# ============================
#     TABELA DE PRODUTOS
# ============================

class Produto(Base):
    __tablename__ = "tb_produtos"

    # --- PK ---
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # --- CAMPOS DO PRODUTO ---
    nome: Mapped[str] = mapped_column(Text, nullable=False)
    codigo: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True)

    # relação com pivot
    firmwares_assoc = relationship(
        "ProdutoFirmware",
        back_populates="produto",
        cascade="all, delete-orphan"
    )

    # relação many-to-many derivada
    firmwares = relationship(
        "Firmware",
        secondary="tb_produtos_firmwares",
        viewonly=True
    )

