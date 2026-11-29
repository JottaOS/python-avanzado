from datetime import datetime

from database.config import Base
from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Viaje(Base):
    __tablename__ = "viajes"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    numero_viaje: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    tipo: Mapped[str] = mapped_column(
        String(20), nullable=False
    )  # 'SALIDA' o 'LLEGADA'
    fecha_hora: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    anden: Mapped[str] = mapped_column(String(10), nullable=False)

    # Claves foráneas
    empresa_id: Mapped[int] = mapped_column(ForeignKey("empresas.id"), nullable=False)
    destino_id: Mapped[int] = mapped_column(ForeignKey("destinos.id"), nullable=False)

    # Relaciones ORM
    empresa: Mapped["Empresa"] = relationship(back_populates="viajes")  # noqa: F821
    destino: Mapped["Destino"] = relationship(back_populates="viajes")  # noqa: F821
