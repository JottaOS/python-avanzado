from db import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column


class TipoActividad(Base):
    __tablename__ = "tipos_actividad"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(50))
