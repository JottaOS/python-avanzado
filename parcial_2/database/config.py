import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# URL de conexión para MySQL (Formato: mysql+pymysql://usuario:contraseña@host:puerto/nombre_base_datos)
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("La variable de entorno DATABASE_URL no está definida.")

# Creación del motor de base de datos
engine = create_engine(DATABASE_URL, echo=True)

# Fábrica de sesiones para las transacciones
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Clase base declarativa para los modelos ORM (SQLAlchemy 2.x)."""


def init_db():
    """Crea todas las tablas en la base de datos si no existen, las elimina previamente si ya existen."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
