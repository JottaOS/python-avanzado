from models import Cliente
from sqlalchemy import select
from sqlalchemy.orm import Session


class ClienteDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self, filtro: str = ""):
        stmt = select(Cliente)
        if filtro:
            stmt = stmt.where(Cliente.nombre_completo.ilike(f"%{filtro}%"))
        return self.db.execute(stmt).scalars().all()

    def crear(self, cliente: Cliente):
        self.db.add(cliente)
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def obtener(self, id_cliente: int):
        return self.db.get(Cliente, id_cliente)

    def editar(self, cliente: Cliente):
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def eliminar(self, cliente: Cliente):
        self.db.delete(cliente)
        self.db.commit()
        return cliente
