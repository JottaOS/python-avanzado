from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Artista


class ArtistaDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self):
        stmt = select(Artista).order_by(Artista.nombre)
        return self.db.execute(stmt).scalars().all()

    def obtener(self, id_artista: int):
        return self.db.get(Artista, id_artista)
