from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import db

if TYPE_CHECKING:
    from app.models.artista import Artista
    from app.models.genero import Genero

CONDICIONES = ("Nuevo", "Usado")


class Vinilo(db.Model):
    __tablename__ = "vinilos"
    __table_args__ = (
        CheckConstraint("precio > 0", name="ck_vinilos_precio"),
        CheckConstraint("stock >= 0", name="ck_vinilos_stock"),
    )

    id_vinilo: Mapped[int] = mapped_column(primary_key=True)
    id_artista: Mapped[int] = mapped_column(ForeignKey("artistas.id_artista"))
    id_genero: Mapped[int] = mapped_column(ForeignKey("generos.id_genero"))
    titulo: Mapped[str] = mapped_column(String(150))
    anio: Mapped[int]
    sello: Mapped[str] = mapped_column(String(100))
    condicion: Mapped[str] = mapped_column(String(10))
    precio: Mapped[int]  # En guaraníes, sin decimales
    stock: Mapped[int] = mapped_column(default=0)
    activo: Mapped[bool] = mapped_column(default=True)

    artista: Mapped["Artista"] = relationship(back_populates="vinilos")
    genero: Mapped["Genero"] = relationship(back_populates="vinilos")
