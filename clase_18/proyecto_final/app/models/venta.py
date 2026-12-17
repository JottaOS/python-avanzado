from datetime import date
from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.cliente import Cliente
from app.models.usuario import Usuario


class Venta(Base):
    __tablename__ = "ventas"

    id_venta: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    id_cliente: Mapped[int] = mapped_column(ForeignKey("clientes.id_cliente"))
    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuarios.id_usuario"))
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12, 0))
    descuento: Mapped[Decimal] = mapped_column(Numeric(12, 0))
    iva: Mapped[Decimal] = mapped_column(Numeric(12, 0))
    total: Mapped[Decimal] = mapped_column(Numeric(12, 0))
    fecha_venta: Mapped[date] = mapped_column(default=date.today)

    cliente: Mapped[Cliente] = relationship()
    usuario: Mapped[Usuario] = relationship()
    detalles: Mapped[list["DetalleVenta"]] = relationship(back_populates="venta")  # noqa: F821
