from database.config import Base
from models.viaje import Viaje
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Destino(Base):
    __tablename__ = "destinos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(255), nullable=False)
    ciudad: Mapped[str] = mapped_column(String(255), nullable=False)

    viajes: Mapped[list["Viaje"]] = relationship(
        back_populates="destino", cascade="all, delete-orphan"
    )
