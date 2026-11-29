from models.destino import Destino
from sqlalchemy import select
from sqlalchemy.orm import Session


class DestinoDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self):
        stmt = select(Destino).order_by(Destino.ciudad)
        return self.db.execute(stmt).scalars().all()
