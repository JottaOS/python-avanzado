from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import db

if TYPE_CHECKING:
    from app.models.vinilo import Vinilo


class Artista(db.Model):
    __tablename__ = "artistas"

    id_artista: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(120), unique=True)
    pais: Mapped[str | None] = mapped_column(String(80))

    vinilos: Mapped[list["Vinilo"]] = relationship(back_populates="artista")
