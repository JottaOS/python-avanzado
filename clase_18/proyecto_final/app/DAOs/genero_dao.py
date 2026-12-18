from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Genero, Vinilo


class GeneroDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self):
        stmt = select(Genero).order_by(Genero.nombre)
        return self.db.execute(stmt).scalars().all()

    def listar_con_cantidad(self, filtro: str = ""):
        """Devuelve tuplas (genero, cantidad de vinilos)."""
        stmt = (
            select(Genero, func.count(Vinilo.id_vinilo))
            .outerjoin(Vinilo, Vinilo.id_genero == Genero.id_genero)
            .group_by(Genero.id_genero)
            .order_by(Genero.nombre)
        )
        termino = filtro.strip()
        if termino:
            stmt = stmt.where(Genero.nombre.ilike(f"%{termino}%"))
        return self.db.execute(stmt).tuples().all()

    def obtener(self, id_genero: int):
        return self.db.get(Genero, id_genero)

    def obtener_por_nombre(self, nombre: str):
        stmt = select(Genero).where(func.lower(Genero.nombre) == nombre.lower())
        return self.db.execute(stmt).scalar_one_or_none()

    def contar_vinilos(self, id_genero: int) -> int:
        stmt = select(func.count()).where(Vinilo.id_genero == id_genero)
        return self.db.execute(stmt).scalar_one()

    def crear(self, genero: Genero):
        self.db.add(genero)
        self.db.commit()
        self.db.refresh(genero)
        return genero

    def editar(self, genero: Genero):
        self.db.commit()
        self.db.refresh(genero)
        return genero

    def eliminar(self, genero: Genero):
        self.db.delete(genero)
        self.db.commit()
        return genero
