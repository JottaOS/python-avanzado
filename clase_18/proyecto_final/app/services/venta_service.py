from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from sqlalchemy import select

from app.DAOs.cliente_dao import ClienteDAO
from app.DAOs.venta_dao import VentaDAO
from app.DAOs.vinilo_dao import ViniloDAO
from app.database import SessionLocal
from app.models import Cliente, DetalleVenta, Venta, Vinilo

IVA_TASA = Decimal("0.10")


def redondear_monto(monto: Decimal) -> Decimal:
    return monto.quantize(Decimal(1), rounding=ROUND_HALF_UP)


# Los precios ya incluyen el IVA: se extrae del total de la línea
def calcular_iva(total: Decimal) -> Decimal:
    return redondear_monto(total * IVA_TASA / (1 + IVA_TASA))


class VentaService:
    def listar(
        self,
        texto: str = "",
        id_cliente: int | None = None,
        desde: date | None = None,
        hasta: date | None = None,
    ):
        if desde and hasta and desde > hasta:
            raise ValueError("La fecha desde no puede ser posterior a la fecha hasta.")
        with SessionLocal() as db:
            return VentaDAO(db).listar_con_cliente(texto, id_cliente, desde, hasta)

    def obtener_detalle(self, id_venta: int):
        with SessionLocal() as db:
            return VentaDAO(db).obtener_con_detalles(id_venta)

    def obtener_opciones(self):
        with SessionLocal() as db:
            clientes = [
                cliente for cliente in ClienteDAO(db).listar() if cliente.estado
            ]
            vinilos = [
                vinilo
                for vinilo in ViniloDAO(db).listar()
                if vinilo.estado and vinilo.stock > 0
            ]
            return clientes, vinilos

    def crear_venta(
        self, id_cliente: int | None, id_usuario: int, lineas: list[dict]
    ) -> int:
        if not id_cliente:
            raise ValueError("Seleccione un cliente activo.")

        cantidades: dict[int, int] = {}
        descuentos: dict[int, int] = {}
        for linea in lineas:
            if not linea["id_vinilo"]:
                continue
            try:
                id_vinilo = int(linea["id_vinilo"])
                cantidad = int(linea["cantidad"])
                descuento = int(linea["descuento"] or 0)
            except ValueError:
                raise ValueError(
                    "La cantidad y el descuento deben ser números enteros."
                ) from None
            if cantidad <= 0:
                raise ValueError("La cantidad de cada vinilo debe ser mayor que cero.")
            if descuento < 0:
                raise ValueError("El descuento no puede ser negativo.")
            cantidades[id_vinilo] = cantidades.get(id_vinilo, 0) + cantidad
            descuentos[id_vinilo] = descuentos.get(id_vinilo, 0) + descuento
        if not cantidades:
            raise ValueError("Agregue al menos un vinilo a la venta.")

        # begin() hace commit si todo sale bien y rollback si se lanza una excepción
        with SessionLocal.begin() as db:
            cliente = db.get(Cliente, id_cliente)
            if cliente is None or not cliente.estado:
                raise ValueError("Seleccione un cliente activo.")

            vinilos: dict[int, Vinilo] = {}
            detalles: list[DetalleVenta] = []
            for id_vinilo, cantidad in cantidades.items():
                # with_for_update bloquea la fila para evitar vender el mismo stock dos veces
                vinilo = db.execute(
                    select(Vinilo)
                    .where(Vinilo.id_vinilo == id_vinilo)
                    .with_for_update()
                ).scalar_one_or_none()
                if vinilo is None or not vinilo.estado:
                    raise ValueError(
                        f"El vinilo con ID {id_vinilo} no está disponible."
                    )
                if vinilo.stock < cantidad:
                    raise ValueError(
                        f"Stock insuficiente para {vinilo.titulo}: "
                        f"disponible {vinilo.stock}, solicitado {cantidad}."
                    )

                subtotal_linea = vinilo.precio_venta * cantidad
                descuento_linea = Decimal(descuentos[id_vinilo])
                if descuento_linea > subtotal_linea:
                    raise ValueError(
                        f"El descuento de {vinilo.titulo} supera su subtotal."
                    )
                detalles.append(
                    DetalleVenta(
                        id_vinilo=id_vinilo,
                        cantidad=cantidad,
                        precio_unitario=vinilo.precio_venta,
                        subtotal=subtotal_linea,
                        descuento=descuento_linea,
                        iva=calcular_iva(subtotal_linea - descuento_linea),
                    )
                )
                vinilos[id_vinilo] = vinilo

            subtotal = sum((detalle.subtotal for detalle in detalles), Decimal(0))
            descuento = sum((detalle.descuento for detalle in detalles), Decimal(0))
            iva = sum((detalle.iva for detalle in detalles), Decimal(0))
            venta = Venta(
                id_cliente=id_cliente,
                id_usuario=id_usuario,
                subtotal=subtotal,
                descuento=descuento,
                iva=iva,
                total=subtotal - descuento,
            )
            db.add(venta)
            db.flush()

            for detalle in detalles:
                detalle.id_venta = venta.id_venta
                db.add(detalle)
                vinilos[detalle.id_vinilo].stock -= detalle.cantidad

            id_venta = venta.id_venta

        return id_venta
