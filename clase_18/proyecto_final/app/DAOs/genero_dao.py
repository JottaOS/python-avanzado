from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Genero


class GeneroDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self):
        stmt = select(Genero).order_by(Genero.nombre)
        return self.db.execute(stmt).scalars().all()

    def obtener(self, id_genero: int):
        return self.db.get(Genero, id_genero)
