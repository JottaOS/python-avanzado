from decimal import Decimal, InvalidOperation

from sqlalchemy import or_, select

from app.database import SessionLocal
from app.models import Producto


def _decimal(valor, nombre: str) -> Decimal:
    try:
        return Decimal(str(valor))
    except InvalidOperation:
        raise ValueError(f"El campo {nombre} debe ser numérico.")


def _validar(datos: dict) -> dict:
    codigo = str(datos.get("codigo") or "").strip()
    descripcion = str(datos.get("descripcion") or "").strip()
    if not codigo or not descripcion:
        raise ValueError("El código y la descripción son obligatorios.")

    precio_compra = _decimal(datos.get("precio_compra"), "precio de compra")
    precio_venta = _decimal(datos.get("precio_venta"), "precio de venta")
    stock = int(datos.get("stock", 0))

    if precio_compra < 0 or precio_venta < 0:
        raise ValueError("Los precios no pueden ser negativos.")
    if precio_venta < precio_compra:
        raise ValueError("El precio de venta no puede ser menor al precio de compra.")
    if stock < 0:
        raise ValueError("El stock no puede ser negativo.")

    return {
        "codigo": codigo,
        "descripcion": descripcion,
        "precio_compra": precio_compra,
        "precio_venta": precio_venta,
        "stock": stock,
    }


def listar(texto: str = "") -> list[dict]:
    consulta = select(Producto).order_by(Producto.descripcion)
    if texto.strip():
        patron = f"%{texto.strip()}%"
        consulta = consulta.where(
            or_(Producto.codigo.like(patron), Producto.descripcion.like(patron))
        )
    with SessionLocal() as db:
        return [p.a_dict() for p in db.scalars(consulta)]


def obtener(id_producto: int) -> dict:
    with SessionLocal() as db:
        producto = db.get(Producto, id_producto)
        if producto is None:
            raise LookupError("Producto no encontrado.")
        return producto.a_dict()


def crear(datos: dict) -> dict:
    valores = _validar(datos)
    with SessionLocal.begin() as db:
        producto = Producto(**valores, estado=bool(datos.get("estado", True)))
        db.add(producto)
        db.flush()
        return producto.a_dict()


def editar(id_producto: int, datos: dict) -> dict:
    valores = _validar(datos)
    with SessionLocal.begin() as db:
        producto = db.get(Producto, id_producto)
        if producto is None:
            raise LookupError("Producto no encontrado.")
        for campo, valor in valores.items():
            setattr(producto, campo, valor)
        producto.estado = bool(datos.get("estado", producto.estado))
        return producto.a_dict()


def eliminar(id_producto: int) -> None:
    with SessionLocal.begin() as db:
        producto = db.get(Producto, id_producto)
        if producto is None:
            raise LookupError("Producto no encontrado.")
        db.delete(producto)
