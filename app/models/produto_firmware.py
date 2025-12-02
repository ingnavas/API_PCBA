from sqlalchemy.orm import  relationship
from sqlalchemy import Column, Integer, ForeignKey
from app.database import Base

class ProdutoFirmware(Base):
    __tablename__ = "tb_produtos_firmwares"

    id = Column(Integer, primary_key=True, index=True)

    produto_id = Column(Integer, ForeignKey("tb_produtos.id"), nullable=False)
    firmware_id = Column(Integer, ForeignKey("tb_firmware.id"), nullable=False)

    # Relacionamentos (lado A e lado B)
    produto = relationship("Produto", back_populates="firmwares_assoc")
    firmware = relationship("Firmware", back_populates="produtos_assoc")

