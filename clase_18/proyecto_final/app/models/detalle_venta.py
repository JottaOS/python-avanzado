from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import db

if TYPE_CHECKING:
    from app.models.venta import Venta
    from app.models.vinilo import Vinilo


class DetalleVenta(db.Model):
    __tablename__ = "detalle_ventas"
    __table_args__ = (CheckConstraint("cantidad > 0", name="ck_detalle_cantidad"),)

    id_detalle: Mapped[int] = mapped_column(primary_key=True)
    id_venta: Mapped[int] = mapped_column(ForeignKey("ventas.id_venta"))
    id_vinilo: Mapped[int] = mapped_column(ForeignKey("vinilos.id_vinilo"))
    cantidad: Mapped[int]
    # Se guarda el precio del momento: el del vinilo puede cambiar después
    precio_unitario: Mapped[int]

    venta: Mapped["Venta"] = relationship(back_populates="detalles")
    vinilo: Mapped["Vinilo"] = relationship()
