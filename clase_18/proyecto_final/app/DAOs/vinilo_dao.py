from sqlalchemy import or_, select
from sqlalchemy.orm import Session, joinedload

from app.models import Artista, Vinilo


class ViniloDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(
        self,
        filtro: str = "",
        id_genero: int | None = None,
        condicion: str = "",
        precio_max: int | None = None,
    ):
        # joinedload trae el artista y el género antes de que se cierre la sesión
        stmt = (
            select(Vinilo)
            .join(Artista, Vinilo.id_artista == Artista.id_artista)
            .options(joinedload(Vinilo.artista), joinedload(Vinilo.genero))
        )
        termino = filtro.strip()
        if termino:
            patron = f"%{termino}%"
            stmt = stmt.where(
                or_(
                    Vinilo.titulo.ilike(patron),
                    Vinilo.sello.ilike(patron),
                    Artista.nombre.ilike(patron),
                )
            )
        if id_genero is not None:
            stmt = stmt.where(Vinilo.id_genero == id_genero)
        if condicion:
            stmt = stmt.where(Vinilo.condicion == condicion)
        if precio_max is not None:
            stmt = stmt.where(Vinilo.precio_venta <= precio_max)
        stmt = stmt.order_by(Artista.nombre, Vinilo.anio)
        return self.db.execute(stmt).scalars().all()

    def listar_disponibles(self):
        """Vinilos que se pueden vender: activos y con stock."""
        stmt = (
            select(Vinilo)
            .join(Artista, Vinilo.id_artista == Artista.id_artista)
            .options(joinedload(Vinilo.artista))
            .where(Vinilo.estado.is_(True), Vinilo.stock > 0)
            .order_by(Artista.nombre, Vinilo.titulo)
        )
        return self.db.execute(stmt).scalars().all()

    def listar_stock_bajo(self, limite: int):
        stmt = (
            select(Vinilo)
            .options(joinedload(Vinilo.artista))
            .where(Vinilo.estado.is_(True), Vinilo.stock <= limite)
            .order_by(Vinilo.stock, Vinilo.titulo)
        )
        return self.db.execute(stmt).scalars().all()

    def crear(self, vinilo: Vinilo):
        self.db.add(vinilo)
        self.db.commit()
        self.db.refresh(vinilo)
        return vinilo

    def obtener(self, id_vinilo: int):
        return self.db.get(Vinilo, id_vinilo)

    def editar(self, vinilo: Vinilo):
        self.db.commit()
        self.db.refresh(vinilo)
        return vinilo

    def eliminar(self, vinilo: Vinilo):
        self.db.delete(vinilo)
        self.db.commit()
        return vinilo
