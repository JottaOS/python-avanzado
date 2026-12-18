from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models import Cliente, Venta


class ClienteDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self, filtro: str = "", estado: bool | None = None):
        stmt = select(Cliente)
        termino = filtro.strip()
        if termino:
            patron = f"%{termino}%"
            stmt = stmt.where(
                or_(
                    Cliente.nombre_completo.ilike(patron),
                    Cliente.documento.ilike(patron),
                    Cliente.email.ilike(patron),
                )
            )
        if estado is not None:
            stmt = stmt.where(Cliente.estado == estado)
        stmt = stmt.order_by(Cliente.nombre_completo)
        return self.db.execute(stmt).scalars().all()

    def obtener(self, id_cliente: int):
        return self.db.get(Cliente, id_cliente)

    def obtener_por_documento(self, documento: str):
        stmt = select(Cliente).where(Cliente.documento == documento)
        return self.db.execute(stmt).scalar_one_or_none()

    def contar_ventas(self, id_cliente: int) -> int:
        stmt = select(func.count()).where(Venta.id_cliente == id_cliente)
        return self.db.execute(stmt).scalar_one()

    def crear(self, cliente: Cliente):
        self.db.add(cliente)
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def editar(self, cliente: Cliente):
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def eliminar(self, cliente: Cliente):
        self.db.delete(cliente)
        self.db.commit()
        return cliente
