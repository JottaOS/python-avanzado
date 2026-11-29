from database.config import Base
from models.viaje import Viaje
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Empresa(Base):
    __tablename__ = "empresas"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    ruc: Mapped[str] = mapped_column(String(20), nullable=False)

    # Relación uno a muchos con Viajes
    viajes: Mapped[list["Viaje"]] = relationship(
        back_populates="empresa", cascade="all, delete-orphan"
    )
