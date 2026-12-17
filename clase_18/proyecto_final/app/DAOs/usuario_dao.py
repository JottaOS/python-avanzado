from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Usuario


class UsuarioDAO:
    def __init__(self, db: Session):
        self.db = db

    def obtener(self, id_usuario: int):
        return self.db.get(Usuario, id_usuario)

    def obtener_por_username(self, username: str):
        stmt = select(Usuario).where(Usuario.username == username)
        return self.db.execute(stmt).scalar_one_or_none()
