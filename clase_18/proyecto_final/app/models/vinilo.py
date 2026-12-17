from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.artista import Artista
from app.models.genero import Genero


class Vinilo(Base):
    __tablename__ = "vinilos"

    id_vinilo: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    id_artista: Mapped[int] = mapped_column(ForeignKey("artistas.id_artista"))
    id_genero: Mapped[int] = mapped_column(ForeignKey("generos.id_genero"))
    titulo: Mapped[str] = mapped_column(String(150))
    anio: Mapped[int]
    sello: Mapped[str] = mapped_column(String(100))
    condicion: Mapped[str] = mapped_column(String(10))
    precio_venta: Mapped[Decimal] = mapped_column(Numeric(12, 0))
    stock: Mapped[int] = mapped_column(default=0)
    estado: Mapped[bool] = mapped_column(default=True)

    artista: Mapped[Artista] = relationship()
    genero: Mapped[Genero] = relationship()
