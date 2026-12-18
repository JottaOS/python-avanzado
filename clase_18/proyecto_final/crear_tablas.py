"""Crea las tablas, el usuario inicial y unos datos de ejemplo."""

from os import getenv

from app.database import Base, SessionLocal, engine
from app.models import Artista, Cliente, Genero, Usuario, Venta, Vinilo
from app.services.venta_service import VentaService
from sqlalchemy import select
from werkzeug.security import generate_password_hash


def crear_usuario_inicial(db):
    if db.scalars(select(Usuario)).first():
        return
    username = getenv("ADMIN_USERNAME")
    password = getenv("ADMIN_PASSWORD")
    if not username or not password:
        raise SystemExit(
            "Configure ADMIN_USERNAME y ADMIN_PASSWORD en el archivo .env."
        )
    db.add(Usuario(username=username, password=generate_password_hash(password)))


def cargar_datos_ejemplo(db):
    if db.scalars(select(Artista)).first():
        return
    rock = Genero(nombre="Rock")
    jazz = Genero(nombre="Jazz")
    pink_floyd = Artista(nombre="Pink Floyd", pais="Reino Unido")
    miles_davis = Artista(nombre="Miles Davis", pais="Estados Unidos")
    soda_stereo = Artista(nombre="Soda Stereo", pais="Argentina")
    db.add_all(
        [
            Vinilo(
                titulo="The Dark Side of the Moon",
                anio=1973,
                sello="Harvest",
                condicion="Nuevo",
                precio_venta=320000,
                stock=8,
                artista=pink_floyd,
                genero=rock,
            ),
            Vinilo(
                titulo="Kind of Blue",
                anio=1959,
                sello="Columbia",
                condicion="Usado",
                precio_venta=180000,
                stock=2,
                artista=miles_davis,
                genero=jazz,
            ),
            Vinilo(
                titulo="Canción Animal",
                anio=1990,
                sello="Sony Music",
                condicion="Nuevo",
                precio_venta=290000,
                stock=5,
                artista=soda_stereo,
                genero=rock,
            ),
            Cliente(
                nombre_completo="Ana Gómez",
                documento="1234567",
                email="ana@example.com",
                telefono="0981000000",
                direccion="Av. España 123",
            ),
            Cliente(
                nombre_completo="Carlos Benítez",
                documento="7654321",
                email="carlos@example.com",
                telefono="0971000000",
                direccion="Mcal. López 456",
            ),
        ]
    )


def cargar_ventas_ejemplo():
    """Registra ventas con el mismo servicio que usa la web (descuenta stock)."""
    with SessionLocal() as db:
        if db.scalars(select(Venta)).first():
            return
        usuario = db.scalars(select(Usuario)).first()
        ana = db.scalars(select(Cliente).where(Cliente.documento == "1234567")).first()
        vinilos = {v.titulo: v.id_vinilo for v in db.scalars(select(Vinilo))}
    if not ana or "Kind of Blue" not in vinilos:
        return
    VentaService().registrar_venta(
        usuario.id_usuario,
        {
            "id_cliente": ana.id_cliente,
            "items": [
                {"id_vinilo": vinilos["The Dark Side of the Moon"], "cantidad": 1},
                {
                    "id_vinilo": vinilos["Kind of Blue"],
                    "cantidad": 1,
                    "descuento": 20000,
                },
            ],
        },
    )


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    with SessionLocal.begin() as db:
        crear_usuario_inicial(db)
        cargar_datos_ejemplo(db)
    cargar_ventas_ejemplo()
    print("Base de datos lista.")
