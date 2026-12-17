"""Acceso a datos de vinilos. El commit lo decide la capa de servicios."""

from sqlalchemy import or_, select
from sqlalchemy.orm import contains_eager, joinedload

from app.database import db
from app.models import Artista, Vinilo


def listar(
    texto: str = "",
    id_genero: int | None = None,
    condicion: str = "",
    precio_max: int | None = None,
) -> list[Vinilo]:
    # Trae artista y género en la misma consulta para no hacer una por cada fila
    consulta = (
        select(Vinilo)
        .join(Vinilo.artista)
        .options(contains_eager(Vinilo.artista), joinedload(Vinilo.genero))
        .order_by(Artista.nombre, Vinilo.anio)
    )
    if texto:
        consulta = consulta.where(
            or_(
                Vinilo.titulo.icontains(texto, autoescape=True),
                Artista.nombre.icontains(texto, autoescape=True),
                Vinilo.sello.icontains(texto, autoescape=True),
            )
        )
    if id_genero is not None:
        consulta = consulta.where(Vinilo.id_genero == id_genero)
    if condicion:
        consulta = consulta.where(Vinilo.condicion == condicion)
    if precio_max is not None:
        consulta = consulta.where(Vinilo.precio <= precio_max)
    return list(db.session.scalars(consulta))


def obtener(id_vinilo: int) -> Vinilo | None:
    return db.session.get(Vinilo, id_vinilo)


def agregar(vinilo: Vinilo) -> None:
    db.session.add(vinilo)


def eliminar(vinilo: Vinilo) -> None:
    db.session.delete(vinilo)
