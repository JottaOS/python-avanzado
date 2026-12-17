from datetime import datetime

from sqlalchemy.exc import IntegrityError

from app.DAOs import artista_dao, genero_dao, vinilo_dao
from app.database import db
from app.excepciones import ErrorValidacion, NoEncontrado
from app.models import Artista, Genero, Vinilo
from app.models.vinilo import CONDICIONES
from app.services.validaciones import entero, texto

ID_MAXIMO = 2_147_483_647


def _validar(datos: dict) -> dict:
    valores = {
        "titulo": texto(datos, "titulo", "título", 150),
        "sello": texto(datos, "sello", "sello", 100),
        "anio": entero(datos, "anio", "año", 1900, datetime.now().astimezone().year),
        "precio": entero(datos, "precio", "precio", 1, 100_000_000),
        "stock": entero(datos, "stock", "stock", 0, 100_000),
        "id_artista": entero(datos, "id_artista", "artista", 1, ID_MAXIMO),
        "id_genero": entero(datos, "id_genero", "género", 1, ID_MAXIMO),
        "condicion": datos.get("condicion", ""),
        "activo": bool(datos.get("activo")),
    }
    if valores["condicion"] not in CONDICIONES:
        raise ErrorValidacion("Seleccioná una condición válida.")
    if artista_dao.obtener(valores["id_artista"]) is None:
        raise ErrorValidacion("El artista seleccionado no existe.")
    if genero_dao.obtener(valores["id_genero"]) is None:
        raise ErrorValidacion("El género seleccionado no existe.")
    return valores


def listar(
    texto_busqueda: str = "",
    id_genero: int | None = None,
    condicion: str = "",
    precio_max: int | None = None,
) -> list[Vinilo]:
    return vinilo_dao.listar(texto_busqueda.strip(), id_genero, condicion, precio_max)


def obtener(id_vinilo: int) -> Vinilo:
    vinilo = vinilo_dao.obtener(id_vinilo)
    if vinilo is None:
        raise NoEncontrado("Vinilo no encontrado.")
    return vinilo


def crear(datos: dict) -> Vinilo:
    vinilo = Vinilo(**_validar(datos))
    vinilo_dao.agregar(vinilo)
    db.session.commit()
    return vinilo


def editar(id_vinilo: int, datos: dict) -> Vinilo:
    vinilo = obtener(id_vinilo)
    for campo, valor in _validar(datos).items():
        setattr(vinilo, campo, valor)
    db.session.commit()
    return vinilo


def eliminar(id_vinilo: int) -> None:
    vinilo_dao.eliminar(obtener(id_vinilo))
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        raise ErrorValidacion(
            "No se puede eliminar: el vinilo tiene ventas. Podés marcarlo como inactivo."
        ) from None


def opciones_formulario() -> tuple[list[Artista], list[Genero]]:
    return artista_dao.listar(), genero_dao.listar()
