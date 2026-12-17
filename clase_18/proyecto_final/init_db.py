"""Crea las tablas, el usuario inicial y datos de ejemplo.

Se puede ejecutar varias veces: no borra ni duplica información.
"""

from os import getenv

from app import create_app
from app.database import db
from app.models import Artista, Cliente, Genero, Usuario, Vinilo
from sqlalchemy import select
from werkzeug.security import generate_password_hash


def crear_usuario_inicial():
    if db.session.scalar(select(Usuario).limit(1)):
        return
    username = getenv("ADMIN_USERNAME")
    password = getenv("ADMIN_PASSWORD")
    if not username or not password:
        raise SystemExit("Definí ADMIN_USERNAME y ADMIN_PASSWORD en el archivo .env.")
    db.session.add(
        Usuario(username=username, password_hash=generate_password_hash(password))
    )


def cargar_datos_ejemplo():
    if db.session.scalar(select(Artista).limit(1)):
        return
    rock = Genero(nombre="Rock")
    jazz = Genero(nombre="Jazz")
    pink_floyd = Artista(nombre="Pink Floyd", pais="Reino Unido")
    miles_davis = Artista(nombre="Miles Davis", pais="Estados Unidos")
    soda_stereo = Artista(nombre="Soda Stereo", pais="Argentina")
    db.session.add_all(
        [
            Vinilo(
                titulo="The Dark Side of the Moon",
                anio=1973,
                sello="Harvest",
                condicion="Nuevo",
                precio=320000,
                stock=8,
                artista=pink_floyd,
                genero=rock,
            ),
            Vinilo(
                titulo="Kind of Blue",
                anio=1959,
                sello="Columbia",
                condicion="Usado",
                precio=180000,
                stock=2,
                artista=miles_davis,
                genero=jazz,
            ),
            Vinilo(
                titulo="Canción Animal",
                anio=1990,
                sello="Sony Music",
                condicion="Nuevo",
                precio=290000,
                stock=5,
                artista=soda_stereo,
                genero=rock,
            ),
            Cliente(
                nombre="Cliente de ejemplo",
                documento="1234567",
                email="cliente@example.com",
                telefono="0981000000",
            ),
        ]
    )


if __name__ == "__main__":
    with create_app().app_context():
        db.create_all()
        crear_usuario_inicial()
        cargar_datos_ejemplo()
        db.session.commit()
    print("Base de datos lista.")
