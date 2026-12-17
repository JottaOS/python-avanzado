from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.venta import Venta
from app.models.vinilo import Vinilo


class DetalleVenta(Base):
    __tablename__ = "detalle_ventas"

    id_detalle: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    id_venta: Mapped[int] = mapped_column(ForeignKey("ventas.id_venta"))
    id_vinilo: Mapped[int] = mapped_column(ForeignKey("vinilos.id_vinilo"))
    cantidad: Mapped[int] = mapped_column(default=1)
    precio_unitario: Mapped[Decimal] = mapped_column(Numeric(12, 0))
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12, 0))
    descuento: Mapped[Decimal] = mapped_column(Numeric(12, 0))
    iva: Mapped[Decimal] = mapped_column(Numeric(12, 0))

    venta: Mapped[Venta] = relationship(back_populates="detalles")
    vinilo: Mapped[Vinilo] = relationship()
