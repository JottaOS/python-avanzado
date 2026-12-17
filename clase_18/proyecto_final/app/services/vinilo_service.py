from datetime import date
from decimal import Decimal

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.DAOs.artista_dao import ArtistaDAO
from app.DAOs.genero_dao import GeneroDAO
from app.DAOs.vinilo_dao import ViniloDAO
from app.database import SessionLocal
from app.models import Vinilo

CONDICIONES = ("Nuevo", "Usado")
ENTERO_MAXIMO = 2_147_483_647


def _entero(valor, nombre: str) -> int:
    try:
        numero = int(valor)
    except ValueError:
        raise ValueError(f"El campo {nombre} debe ser un número entero.") from None
    if numero > ENTERO_MAXIMO:
        raise ValueError(f"El campo {nombre} es demasiado grande.")
    return numero


class ViniloService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def validar_datos(self, db: Session, datos: dict) -> dict:
        campos = {
            "titulo": "título",
            "id_artista": "artista",
            "id_genero": "género",
            "anio": "año",
            "sello": "sello",
            "precio_venta": "precio de venta",
            "stock": "stock",
        }
        faltantes = [
            nombre for campo, nombre in campos.items() if not datos[campo].strip()
        ]
        if faltantes:
            raise ValueError(
                f"Complete los campos obligatorios: {', '.join(faltantes)}."
            )

        id_artista = _entero(datos["id_artista"], "artista")
        id_genero = _entero(datos["id_genero"], "género")
        anio = _entero(datos["anio"], "año")
        precio_venta = _entero(datos["precio_venta"], "precio de venta")
        stock = _entero(datos["stock"], "stock")

        if not 1900 <= anio <= date.today().year:  # noqa: DTZ011
            raise ValueError("El año debe estar entre 1900 y el año actual.")
        if precio_venta <= 0:
            raise ValueError("El precio de venta debe ser mayor que cero.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        if datos["condicion"] not in CONDICIONES:
            raise ValueError("Seleccione una condición válida.")
        if ArtistaDAO(db).obtener(id_artista) is None:
            raise ValueError("Seleccione un artista válido.")
        if GeneroDAO(db).obtener(id_genero) is None:
            raise ValueError("Seleccione un género válido.")

        return {
            "titulo": datos["titulo"].strip(),
            "id_artista": id_artista,
            "id_genero": id_genero,
            "anio": anio,
            "sello": datos["sello"].strip(),
            "condicion": datos["condicion"],
            "precio_venta": Decimal(precio_venta),
            "stock": stock,
            "estado": datos["estado"],
        }

    # -----------------------------
    # CREAR VINILO
    # -----------------------------
    def crear_vinilo(self, datos: dict):
        with SessionLocal() as db:
            vinilo = Vinilo(**self.validar_datos(db, datos))
            return ViniloDAO(db).crear(vinilo)

    # -----------------------------
    # EDITAR VINILO
    # -----------------------------
    def editar_vinilo(self, id_vinilo: int, datos: dict):
        with SessionLocal() as db:
            dao = ViniloDAO(db)
            vinilo = dao.obtener(id_vinilo)
            if not vinilo:
                raise ValueError("Vinilo no encontrado.")
            for campo, valor in self.validar_datos(db, datos).items():
                setattr(vinilo, campo, valor)
            return dao.editar(vinilo)

    # -----------------------------
    # BÚSQUEDA
    # -----------------------------
    def buscar(
        self,
        texto: str = "",
        id_genero: int | None = None,
        condicion: str = "",
        precio_max: int | None = None,
    ):
        with SessionLocal() as db:
            return ViniloDAO(db).listar(texto, id_genero, condicion, precio_max)

    def obtener(self, id_vinilo: int):
        with SessionLocal() as db:
            return ViniloDAO(db).obtener(id_vinilo)

    def obtener_opciones(self):
        with SessionLocal() as db:
            return ArtistaDAO(db).listar(), GeneroDAO(db).listar()

    # -----------------------------
    # ELIMINAR VINILO
    # -----------------------------
    def eliminar_vinilo(self, id_vinilo: int):
        with SessionLocal() as db:
            dao = ViniloDAO(db)
            vinilo = dao.obtener(id_vinilo)
            if not vinilo:
                raise ValueError("Vinilo no encontrado.")
            try:
                return dao.eliminar(vinilo)
            except IntegrityError:
                raise ValueError(
                    "No se puede eliminar: el vinilo tiene ventas. "
                    "Puede marcarlo como inactivo."
                ) from None
