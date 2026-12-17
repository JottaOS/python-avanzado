import sqlite3

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)


@event.listens_for(Engine, "connect")
def activar_claves_foraneas(conexion, _registro):
    """SQLite ignora las claves foráneas si no se activan en cada conexión."""
    if isinstance(conexion, sqlite3.Connection):
        conexion.execute("PRAGMA foreign_keys=ON")
