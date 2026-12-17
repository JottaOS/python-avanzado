from sqlalchemy import select

from app.database import db
from app.models import Usuario


def obtener(id_usuario: int) -> Usuario | None:
    return db.session.get(Usuario, id_usuario)


def obtener_por_username(username: str) -> Usuario | None:
    return db.session.scalar(select(Usuario).where(Usuario.username == username))
