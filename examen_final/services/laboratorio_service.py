from db import SessionLocal
from models.laboratorio import Laboratorio
from sqlalchemy import select


def _validar(datos: dict) -> dict:
    nombre = str(datos.get("nombre") or "").strip()
    equipamiento = str(datos.get("equipamiento") or "").strip()
    capacidad = datos.get("capacidad")
    estado = datos.get("estado", "activo")

    if not nombre or not equipamiento:
        raise ValueError("nombre y equipamiento son obligatorios")

    return {
        "nombre": nombre,
        "equipamiento": equipamiento,
        "capacidad": capacidad,
        "estado ": estado,
    }


def listar() -> list[dict]:
    with SessionLocal() as db:
        return [
            lab.a_dict()
            for lab in db.scalars(select(Laboratorio).order_by(Laboratorio.nombre))
        ]


def obtener(id: int) -> dict:
    with SessionLocal() as db:
        laboratorio = db.get(Laboratorio, id)
        if laboratorio is None:
            raise LookupError("Laboratorio no encontrado")

        return laboratorio.a_dict()


def crear(datos: dict) -> dict:
    valores = _validar(datos)

    with SessionLocal.begin() as db:
        laboratorio = Laboratorio(**valores)
        db.add(laboratorio)
        db.flush()
        return laboratorio.a_dict()


def editar(id: int, datos: dict) -> dict:
    valores = _validar(datos)

    with SessionLocal.begin() as db:
        laboratorio = db.get(Laboratorio, id)
        if laboratorio is None:
            raise LookupError("Laboratorio no encontrado")

        for campo, valor in valores.items():
            setattr(laboratorio, campo, valor)

        return laboratorio.a_dict()


def eliminar(id: int) -> None:
    with SessionLocal.begin() as db:
        laboratorio = db.get(Laboratorio, id)
        if laboratorio is None:
            raise LookupError("Laboratorio no encontrado")

        db.delete(laboratorio)
