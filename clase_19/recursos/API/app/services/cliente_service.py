from sqlalchemy import or_, select

from app.database import SessionLocal
from app.models import Cliente

CAMPOS = ("nombre_completo", "documento", "email", "telefono", "direccion")


def _validar(datos: dict) -> dict:
    faltantes = [c for c in CAMPOS if not str(datos.get(c) or "").strip()]
    if faltantes:
        raise ValueError(f"Complete los campos obligatorios: {', '.join(faltantes)}.")
    return {c: str(datos[c]).strip() for c in CAMPOS}


def listar(texto: str = "") -> list[dict]:
    consulta = select(Cliente).order_by(Cliente.nombre_completo)
    if texto.strip():
        patron = f"%{texto.strip()}%"
        consulta = consulta.where(
            or_(Cliente.nombre_completo.like(patron), Cliente.documento.like(patron))
        )
    with SessionLocal() as db:
        return [c.a_dict() for c in db.scalars(consulta)]


def obtener(id_cliente: int) -> dict:
    with SessionLocal() as db:
        cliente = db.get(Cliente, id_cliente)
        if cliente is None:
            raise LookupError("Cliente no encontrado.")
        return cliente.a_dict()


def crear(datos: dict) -> dict:
    valores = _validar(datos)
    with SessionLocal.begin() as db:
        cliente = Cliente(**valores, estado=bool(datos.get("estado", True)))
        db.add(cliente)
        db.flush()
        return cliente.a_dict()


def editar(id_cliente: int, datos: dict) -> dict:
    valores = _validar(datos)
    with SessionLocal.begin() as db:
        cliente = db.get(Cliente, id_cliente)
        if cliente is None:
            raise LookupError("Cliente no encontrado.")
        for campo, valor in valores.items():
            setattr(cliente, campo, valor)
        cliente.estado = bool(datos.get("estado", cliente.estado))
        return cliente.a_dict()


def eliminar(id_cliente: int) -> None:
    with SessionLocal.begin() as db:
        cliente = db.get(Cliente, id_cliente)
        if cliente is None:
            raise LookupError("Cliente no encontrado.")
        db.delete(cliente)
