from datetime import date
from decimal import Decimal

from app.DAOs.cliente_dao import ClienteDAO
from app.DAOs.venta_dao import VentaDAO
from app.DAOs.vinilo_dao import ViniloDAO
from app.database import SessionLocal
from app.models import DetalleVenta, Venta
from app.services.validaciones import entero

# Los precios ya incluyen el IVA del 10 %: IVA = total / 11
DIVISOR_IVA = 11


class VentaService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def _leer_items(self, items: list[dict]) -> list[dict]:
        """Convierte las filas del formulario en enteros e ignora las vacías."""
        resultado = []
        vistos = set()
        for numero, item in enumerate(items, start=1):
            if not any(str(valor).strip() for valor in item.values()):
                continue
            if not str(item.get("id_vinilo", "")).strip():
                raise ValueError(f"Seleccione el vinilo del ítem {numero}.")
            id_vinilo = entero(item["id_vinilo"], f"vinilo del ítem {numero}")
            cantidad = entero(item.get("cantidad", ""), f"cantidad del ítem {numero}")
            descuento_texto = str(item.get("descuento", "")).strip() or "0"
            descuento = entero(descuento_texto, f"descuento del ítem {numero}")
            if cantidad <= 0:
                raise ValueError(
                    f"La cantidad del ítem {numero} debe ser mayor que cero."
                )
            if descuento < 0:
                raise ValueError(
                    f"El descuento del ítem {numero} no puede ser negativo."
                )
            if id_vinilo in vistos:
                raise ValueError(
                    "Un vinilo aparece en más de un ítem: sume las cantidades en uno solo."
                )
            vistos.add(id_vinilo)
            resultado.append(
                {"id_vinilo": id_vinilo, "cantidad": cantidad, "descuento": descuento}
            )
        if not resultado:
            raise ValueError("Agregue al menos un vinilo a la venta.")
        return resultado

    # -----------------------------
    # REGISTRAR VENTA
    # -----------------------------
    def registrar_venta(self, id_usuario: int, datos: dict):
        """Valida, calcula totales y descuenta stock en una sola transacción."""
        if not str(datos.get("id_cliente", "")).strip():
            raise ValueError("Seleccione un cliente.")
        id_cliente = entero(datos["id_cliente"], "cliente")
        items = self._leer_items(datos["items"])

        # Si algo falla antes del commit, la sesión se cierra sin guardar nada
        with SessionLocal() as db:
            cliente = ClienteDAO(db).obtener(id_cliente)
            if cliente is None:
                raise ValueError("Seleccione un cliente válido.")
            if not cliente.estado:
                raise ValueError("El cliente está inactivo: no puede comprar.")

            dao = VentaDAO(db)
            vinilos = dao.obtener_vinilos_para_venta([i["id_vinilo"] for i in items])
            venta = Venta(
                id_cliente=id_cliente,
                id_usuario=id_usuario,
                subtotal=Decimal(0),
                descuento=Decimal(0),
                iva=Decimal(0),
                total=Decimal(0),
            )
            for item in items:
                vinilo = vinilos.get(item["id_vinilo"])
                if vinilo is None or not vinilo.estado:
                    raise ValueError("Uno de los vinilos no existe o está inactivo.")
                if item["cantidad"] > vinilo.stock:
                    raise ValueError(
                        f"Stock insuficiente de «{vinilo.titulo}»: "
                        f"quedan {vinilo.stock} unidades."
                    )
                subtotal = vinilo.precio_venta * item["cantidad"]
                descuento = Decimal(item["descuento"])
                if descuento > subtotal:
                    raise ValueError(
                        f"El descuento de «{vinilo.titulo}» supera su subtotal."
                    )
                iva = (subtotal - descuento) // DIVISOR_IVA

                venta.detalles.append(
                    DetalleVenta(
                        vinilo=vinilo,
                        cantidad=item["cantidad"],
                        precio_unitario=vinilo.precio_venta,
                        subtotal=subtotal,
                        descuento=descuento,
                        iva=iva,
                    )
                )
                vinilo.stock -= item["cantidad"]
                venta.subtotal += subtotal
                venta.descuento += descuento
                venta.iva += iva

            venta.total = venta.subtotal - venta.descuento
            return dao.guardar(venta)

    # -----------------------------
    # CONSULTAS
    # -----------------------------
    def buscar(
        self,
        texto: str = "",
        id_cliente: int | None = None,
        desde: date | None = None,
        hasta: date | None = None,
    ):
        if desde and hasta and desde > hasta:
            raise ValueError("La fecha «desde» no puede ser posterior a «hasta».")
        with SessionLocal() as db:
            return VentaDAO(db).listar(texto, id_cliente, desde, hasta)

    def obtener(self, id_venta: int):
        with SessionLocal() as db:
            return VentaDAO(db).obtener_con_detalles(id_venta)

    def obtener_opciones(self):
        """Clientes activos y vinilos disponibles para el formulario."""
        with SessionLocal() as db:
            clientes = ClienteDAO(db).listar(estado=True)
            vinilos = ViniloDAO(db).listar_disponibles()
            return clientes, vinilos
