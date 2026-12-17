"""Crea la base de datos, las tablas y unos datos de ejemplo. Ejecutar una sola vez."""
from sqlalchemy import create_engine, select, text
from sqlalchemy.engine import make_url

from app.config import DATABASE_URL
from app.database import Base, SessionLocal, engine
from app.models import Cliente, Producto


def crear_base_si_no_existe():
    url = make_url(DATABASE_URL)
    if not url.drivername.startswith("mysql"):
        return
    # Se conecta a la base de sistema "mysql" (siempre existe) para poder crear la nuestra
    servidor = create_engine(url.set(database="mysql"), isolation_level="AUTOCOMMIT")
    with servidor.connect() as conexion:
        conexion.execute(
            text(f"CREATE DATABASE IF NOT EXISTS `{url.database}` CHARACTER SET utf8mb4")
        )


def cargar_datos_ejemplo():
    with SessionLocal.begin() as db:
        if db.scalars(select(Cliente)).first():
            return
        db.add_all(
            [
                Cliente(nombre_completo="Ana Gómez", documento="1234567", email="ana@mail.com",
                        telefono="0981123456", direccion="Av. España 123"),
                Cliente(nombre_completo="Luis Benítez", documento="2345678", email="luis@mail.com",
                        telefono="0982234567", direccion="Calle Palma 456"),
                Producto(codigo="NB-001", descripcion="Notebook 15 pulgadas",
                         precio_compra=3500000, precio_venta=4200000, stock=10),
                Producto(codigo="MS-001", descripcion="Mouse inalámbrico",
                         precio_compra=60000, precio_venta=90000, stock=50),
                Producto(codigo="TC-001", descripcion="Teclado mecánico",
                         precio_compra=250000, precio_venta=350000, stock=25),
            ]
        )


if __name__ == "__main__":
    crear_base_si_no_existe()
    Base.metadata.create_all(bind=engine)
    cargar_datos_ejemplo()
    print("Base de datos lista.")
