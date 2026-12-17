from sqlalchemy import select

from app.database import db
from app.models import Artista


def listar() -> list[Artista]:
    return list(db.session.scalars(select(Artista).order_by(Artista.nombre)))


def obtener(id_artista: int) -> Artista | None:
    return db.session.get(Artista, id_artista)
