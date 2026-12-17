from sqlalchemy import select

from app.database import db
from app.models import Genero


def listar() -> list[Genero]:
    return list(db.session.scalars(select(Genero).order_by(Genero.nombre)))


def obtener(id_genero: int) -> Genero | None:
    return db.session.get(Genero, id_genero)
