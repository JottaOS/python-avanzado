from datetime import date

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.models import Cliente, DetalleVenta, Venta, Vinilo


class VentaDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar_con_cliente(
        self,
        filtro: str = "",
        id_cliente: int | None = None,
        desde: date | None = None,
        hasta: date | None = None,
    ):
        stmt = (
            select(Venta)
            .join(Cliente, Venta.id_cliente == Cliente.id_cliente)
            .options(joinedload(Venta.cliente), joinedload(Venta.usuario))
        )
        termino = filtro.strip()
        if termino:
            patron = f"%{termino}%"
            stmt = stmt.where(
                or_(
                    Cliente.nombre_completo.ilike(patron),
                    Cliente.documento.ilike(patron),
                )
            )
        if id_cliente is not None:
            stmt = stmt.where(Venta.id_cliente == id_cliente)
        if desde is not None:
            stmt = stmt.where(Venta.fecha_venta >= desde)
        if hasta is not None:
            stmt = stmt.where(Venta.fecha_venta <= hasta)
        stmt = stmt.order_by(Venta.fecha_venta.desc(), Venta.id_venta.desc())
        return self.db.execute(stmt).scalars().all()

    def resumen_del_dia(self, fecha: date):
        stmt = select(func.count(), func.coalesce(func.sum(Venta.total), 0)).where(
            Venta.fecha_venta == fecha
        )
        return self.db.execute(stmt).one()

    def obtener_con_detalles(self, id_venta: int):
        stmt = (
            select(Venta)
            .where(Venta.id_venta == id_venta)
            .options(
                joinedload(Venta.cliente),
                joinedload(Venta.usuario),
                selectinload(Venta.detalles)
                .joinedload(DetalleVenta.vinilo)
                .joinedload(Vinilo.artista),
            )
        )
        return self.db.execute(stmt).scalar_one_or_none()
