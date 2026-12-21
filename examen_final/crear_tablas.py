from config import DATABASE_URL
from db import Base, SessionLocal, engine
from models.laboratorio import Laboratorio
from models.tipo_actividad import TipoActividad
from models.usuario import Usuario
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from werkzeug.security import generate_password_hash


def crear_base_si_no_existe():
    url = make_url(DATABASE_URL)
    if not url.drivername.startswith("mysql"):
        return
    # Se conecta a la base de sistema "mysql" (siempre existe) para poder crear la nuestra
    servidor = create_engine(url.set(database="mysql"), isolation_level="AUTOCOMMIT")
    with servidor.connect() as conexion:
        conexion.execute(
            text(
                f"CREATE DATABASE IF NOT EXISTS `{url.database}` CHARACTER SET utf8mb4"
            )
        )


def cargar_datos_prueba():
    with SessionLocal.begin() as db:
        db.add_all(
            [
                Laboratorio(
                    nombre="Lab 1", capacidad=30, equipamiento="30 PCs y proyector"
                ),
                Laboratorio(
                    nombre="Lab 2", capacidad=30, equipamiento="30 PCs y proyector"
                ),
                Laboratorio(
                    nombre="Lab 3", capacidad=30, equipamiento="30 PCs y proyector"
                ),
                Laboratorio(
                    nombre="Lab 4",
                    capacidad=30,
                    equipamiento="30 PCs y proyector",
                    estado="mantenimiento",
                ),
                TipoActividad(nombre="Clase"),
                TipoActividad(nombre="Taller"),
                TipoActividad(nombre="Examen"),
                Usuario(
                    nombre="Docente",
                    correo="docente@gmail.com",
                    password_hash=generate_password_hash("123"),
                    rol="docente",
                ),
            ]
        )


if __name__ == "__main__":
    crear_base_si_no_existe()
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    cargar_datos_prueba()
    print("base lista")
