from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer
from app.database import Base


class TipoIdentificador(Base):
    __tablename__ = "tb_tipo_identificador"

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    nome_tipo_id: Mapped[str] = mapped_column(String, nullable=False)
