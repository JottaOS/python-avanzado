from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import Config

engine = create_engine(Config.DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


# SQLite ignora las claves foráneas si no se activan en cada conexión
if engine.dialect.name == "sqlite":

    @event.listens_for(engine, "connect")
    def activar_claves_foraneas(conexion, _registro):
        conexion.execute("PRAGMA foreign_keys=ON")
