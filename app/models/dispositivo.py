from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, Text, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import INET, JSONB
from app.database import Base


class Dispositivo(Base):
    __tablename__ = "tb_dispositivos"

    # --- Chave primária ---
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

# ---- CHAVE ESTRANGEIRA (para tb_tipos_dispositivos) ----
    tipo_id: Mapped[int] = mapped_column(Integer, ForeignKey("tb_tipos_dispositivos.id"), nullable=False)

    # ---- RELACIONAMENTO ----
    tipo = relationship("TipoDispositivo", lazy="joined")  # joined é opcional, mas útil

    # --- FKs → TipoIdentificador ---
    tipo_id_primario: Mapped[int] = mapped_column(Integer,ForeignKey("tb_tipo_identificador.id"),nullable=True)
    tipo_primario = relationship("TipoIdentificador",foreign_keys=[tipo_id_primario],lazy="joined")
    id_primario: Mapped[str] = mapped_column(Text, nullable=True)

    tipo_id_secundario: Mapped[int] = mapped_column(Integer,ForeignKey("tb_tipo_identificador.id"),nullable=True)
    tipo_secundario = relationship("TipoIdentificador",foreign_keys=[tipo_id_secundario],lazy="joined")
    id_secundario: Mapped[str] = mapped_column(Text, nullable=True)



    # status
    ativo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    # --- IP / SSID / Portas IP 1 ---
    ip_1: Mapped[str] = mapped_column(INET, nullable=True)
    ssid_ip_1: Mapped[str] = mapped_column(Text, nullable=True)
    portas_ip_1: Mapped[dict] = mapped_column(JSONB, nullable=True)

    # --- IP / SSID / Portas IP 2 ---
    ip_2: Mapped[str] = mapped_column(INET, nullable=True)
    ssid_ip_2: Mapped[str] = mapped_column(Text, nullable=True)
    portas_ip_2: Mapped[dict] = mapped_column(JSONB, nullable=True)

    # --- Portas COM ---
    primeira_porta_com: Mapped[dict] = mapped_column(JSONB, nullable=True)
    segunda_porta_com: Mapped[dict] = mapped_column(JSONB, nullable=True)
    terceira_porta_com: Mapped[dict] = mapped_column(JSONB, nullable=True)
    quarta_porta_com: Mapped[dict] = mapped_column(JSONB, nullable=True)

    # --- Portas STLINK ---
    primeira_porta_stlink: Mapped[dict] = mapped_column(JSONB, nullable=True)
    segunda_porta_stlink: Mapped[dict] = mapped_column(JSONB, nullable=True)
    terceira_porta_stlink: Mapped[dict] = mapped_column(JSONB, nullable=True)

    # --- Portas JLINK ---
    primeira_porta_jlink: Mapped[dict] = mapped_column(JSONB, nullable=True)
    segunda_porta_jlink: Mapped[dict] = mapped_column(JSONB, nullable=True)