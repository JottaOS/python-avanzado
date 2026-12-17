from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import db

if TYPE_CHECKING:
    from app.models.cliente import Cliente
    from app.models.detalle_venta import DetalleVenta
    from app.models.usuario import Usuario


class Venta(db.Model):
    __tablename__ = "ventas"

    id_venta: Mapped[int] = mapped_column(primary_key=True)
    id_cliente: Mapped[int] = mapped_column(ForeignKey("clientes.id_cliente"))
    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuarios.id_usuario"))
    fecha: Mapped[datetime] = mapped_column(default=datetime.now)
    total: Mapped[int]

    cliente: Mapped["Cliente"] = relationship(back_populates="ventas")
    usuario: Mapped["Usuario"] = relationship()
    detalles: Mapped[list["DetalleVenta"]] = relationship(
        back_populates="venta", cascade="all, delete-orphan"
    )
