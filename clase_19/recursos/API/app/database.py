from datetime import date
from decimal import Decimal

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_pre_ping=True, pool_recycle=280)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    def a_dict(self) -> dict:
        """Convierte las columnas del modelo en un diccionario listo para JSON."""
        datos = {}
        for columna in self.__table__.columns:
            valor = getattr(self, columna.name)
            if isinstance(valor, Decimal):
                valor = int(valor) if valor == valor.to_integral() else float(valor)
            elif isinstance(valor, date):
                valor = valor.isoformat()
            datos[columna.name] = valor
        return datos
