from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Boolean, Text, ForeignKey
from app.database import Base





class Firmware(Base):
    __tablename__ = "tb_firmware"

    # --- Chave primária ---
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # --- Código do firmware ---
    codigo: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)

    # --- Ativo ---
    ativo: Mapped[bool] = mapped_column(Boolean, default=True)

    # ----------------------------------------------------------------------
    # FOREIGN KEYS
    # ----------------------------------------------------------------------

    # FK → Tabela de tipos de firmware
    tipo_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("tb_tipos_firmware.id"),
        nullable=False
    )

    # Relationship para recuperar o nome da tabela tb_tipos_firmware
    tipo = relationship(
        "TipoFirmware",
        foreign_keys=[tipo_id],
        lazy="joined"
    )

    # FK → Tabela de tipos de etapas
    etapa_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("tb_tipos_etapa.id"),
        nullable=False
    )

    # Relationship para recuperar o nome da tabela tb_tipos_etapas
    etapa = relationship(
        "TipoEtapa",
        foreign_keys=[etapa_id],
        lazy="joined"
    )

    # ----------------------------------------------------------------------
    # CAMPOS OPCIONAIS
    # ----------------------------------------------------------------------
    versao: Mapped[str] = mapped_column(String(50), nullable=True)
    descricao: Mapped[str] = mapped_column(Text, nullable=True)
    path: Mapped[str] = mapped_column(Text, nullable=True)
    circuito_integrado_1: Mapped[str] = mapped_column(String(100), nullable=True)
    circuito_integrado_2: Mapped[str] = mapped_column(String(100), nullable=True)
    gravador: Mapped[str] = mapped_column(String(100), nullable=True)
    modo_programacao: Mapped[str] = mapped_column(String(100), nullable=True)

    produtos_assoc = relationship(
        "ProdutoFirmware",
        back_populates="firmware",
        cascade="all, delete-orphan"
    )

    produtos = relationship(
        "Produto",
        secondary="tb_produtos_firmwares",
        viewonly=True
    )


    # ----------------------------------------------------------------------
    # PROPRIEDADE CALCULADA — opcional (não necessária aqui)
    # Deixe no schema, não no model.
    # ----------------------------------------------------------------------
