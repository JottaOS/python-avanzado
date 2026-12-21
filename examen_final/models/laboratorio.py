from db import Base
from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column


class Laboratorio(Base):
    __tablename__ = "laboratorios"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100))
    capacidad: Mapped[int]
    equipamiento: Mapped[str] = mapped_column(String(255))
    estado: Mapped[str] = mapped_column(
        Enum("activo", "mantenimiento"), default="activo"
    )
