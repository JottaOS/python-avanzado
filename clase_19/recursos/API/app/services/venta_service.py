from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from sqlalchemy import select

from app.database import SessionLocal
from app.models import Cliente, DetalleVenta, Producto, Venta

IVA_TASA = Decimal("0.10")


def calcular_iva(subtotal: Decimal) -> Decimal:
    return (subtotal * IVA_TASA).quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def _resumen(venta: Venta) -> dict:
    return {
        **venta.a_dict(),
        "cliente": venta.cliente.nombre_completo,
        "documento": venta.cliente.documento,
    }


def listar(documento: str = "", fecha: date | None = None) -> list[dict]:
    consulta = select(Venta).join(Cliente).order_by(Venta.id_venta.desc())
    if documento.strip():
        consulta = consulta.where(Cliente.documento.like(f"%{documento.strip()}%"))
    if fecha:
        consulta = consulta.where(Venta.fecha_venta == fecha)
    with SessionLocal() as db:
        return [_resumen(v) for v in db.scalars(consulta)]


def obtener(id_venta: int) -> dict:
    with SessionLocal() as db:
        venta = db.get(Venta, id_venta)
        if venta is None:
            raise LookupError("Venta no encontrada.")
        detalles = [
            {**d.a_dict(), "producto": d.producto.descripcion} for d in venta.detalles
        ]
        return {**_resumen(venta), "detalles": detalles}


def crear(id_cliente: int, lineas: list[dict]) -> dict:
    """lineas: [{"id_producto": 1, "cantidad": 2}, ...]"""
    cantidades: dict[int, int] = {}
    for linea in lineas:
        cantidad = int(linea["cantidad"])
        if cantidad <= 0:
            raise ValueError("La cantidad de cada producto debe ser mayor que cero.")
        id_producto = int(linea["id_producto"])
        cantidades[id_producto] = cantidades.get(id_producto, 0) + cantidad
    if not cantidades:
        raise ValueError("Agregue al menos un producto a la venta.")

    # begin() hace commit si todo sale bien y rollback si se lanza una excepción
    with SessionLocal.begin() as db:
        cliente = db.get(Cliente, id_cliente)
        if cliente is None or not cliente.estado:
            raise ValueError("Seleccione un cliente activo.")

        venta = Venta(
            id_cliente=id_cliente,
            subtotal=Decimal(0),
            descuento=Decimal(0),
            iva=Decimal(0),
            total=Decimal(0),
        )
        for id_producto, cantidad in cantidades.items():
            # with_for_update bloquea la fila para evitar vender el mismo stock dos veces
            producto = db.scalars(
                select(Producto)
                .where(Producto.id_producto == id_producto)
                .with_for_update()
            ).one_or_none()
            if producto is None or not producto.estado:
                raise ValueError(f"El producto {id_producto} no está disponible.")
            if producto.stock < cantidad:
                raise ValueError(
                    f"Stock insuficiente para {producto.descripcion}: "
                    f"disponible {producto.stock}, solicitado {cantidad}."
                )

            subtotal = producto.precio_venta * cantidad
            iva = calcular_iva(subtotal)
            venta.detalles.append(
                DetalleVenta(
                    id_producto=id_producto,
                    cantidad=cantidad,
                    precio_unitario=producto.precio_venta,
                    subtotal=subtotal,
                    descuento=Decimal(0),
                    iva=iva,
                )
            )
            producto.stock -= cantidad
            venta.subtotal += subtotal
            venta.iva += iva

        venta.total = venta.subtotal - venta.descuento + venta.iva
        db.add(venta)
        db.flush()
        id_venta = venta.id_venta

    return obtener(id_venta)
