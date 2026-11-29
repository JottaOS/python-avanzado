from models.empresa import Empresa
from sqlalchemy import select
from sqlalchemy.orm import Session


class EmpresaDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self):
        stmt = select(Empresa).order_by(Empresa.nombre)
        return self.db.execute(stmt).scalars().all()
