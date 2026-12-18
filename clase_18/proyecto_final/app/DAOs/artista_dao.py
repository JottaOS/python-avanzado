from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models import Artista, Vinilo


class ArtistaDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self):
        stmt = select(Artista).order_by(Artista.nombre)
        return self.db.execute(stmt).scalars().all()

    def listar_con_cantidad(self, filtro: str = ""):
        """Devuelve tuplas (artista, cantidad de vinilos)."""
        stmt = (
            select(Artista, func.count(Vinilo.id_vinilo))
            .outerjoin(Vinilo, Vinilo.id_artista == Artista.id_artista)
            .group_by(Artista.id_artista)
            .order_by(Artista.nombre)
        )
        termino = filtro.strip()
        if termino:
            patron = f"%{termino}%"
            stmt = stmt.where(
                or_(Artista.nombre.ilike(patron), Artista.pais.ilike(patron))
            )
        return self.db.execute(stmt).tuples().all()

    def obtener(self, id_artista: int):
        return self.db.get(Artista, id_artista)

    def obtener_por_nombre(self, nombre: str):
        stmt = select(Artista).where(func.lower(Artista.nombre) == nombre.lower())
        return self.db.execute(stmt).scalar_one_or_none()

    def contar_vinilos(self, id_artista: int) -> int:
        stmt = select(func.count()).where(Vinilo.id_artista == id_artista)
        return self.db.execute(stmt).scalar_one()

    def crear(self, artista: Artista):
        self.db.add(artista)
        self.db.commit()
        self.db.refresh(artista)
        return artista

    def editar(self, artista: Artista):
        self.db.commit()
        self.db.refresh(artista)
        return artista

    def eliminar(self, artista: Artista):
        self.db.delete(artista)
        self.db.commit()
        return artista
