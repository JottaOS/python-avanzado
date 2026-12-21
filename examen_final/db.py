from datetime import date, time

from config import DATABASE_URL
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    def a_dict(self) -> dict:
        datos = {}
        for columna in self.__table__.columns:
            if columna.name == "password_hash":
                continue

            valor = getattr(self, columna.name)
            if isinstance(valor, (date, time)):
                valor = valor.isoformat()
            datos[columna.name] = valor
        return datos
