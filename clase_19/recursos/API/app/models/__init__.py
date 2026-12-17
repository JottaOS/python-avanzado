# Importar todos los modelos aquí permite que SQLAlchemy resuelva las relaciones por nombre
from app.models.cliente import Cliente
from app.models.detalle_venta import DetalleVenta
from app.models.producto import Producto
from app.models.venta import Venta

__all__ = ["Cliente", "DetalleVenta", "Producto", "Venta"]
