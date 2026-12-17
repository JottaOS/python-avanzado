from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Artista(Base):
    __tablename__ = "artistas"

    id_artista: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(120), unique=True)
    pais: Mapped[str] = mapped_column(String(80))
