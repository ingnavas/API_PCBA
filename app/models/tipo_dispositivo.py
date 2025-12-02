from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import  Integer, Text
from app.database import Base



class TipoDispositivo(Base):
    __tablename__ = "tb_tipos_dispositivos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(Text,nullable=False)
