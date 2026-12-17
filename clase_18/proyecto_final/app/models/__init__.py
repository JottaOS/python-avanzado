# Importar todos los modelos aquí permite que SQLAlchemy resuelva las relaciones por nombre
from app.models.artista import Artista
from app.models.cliente import Cliente
from app.models.detalle_venta import DetalleVenta
from app.models.genero import Genero
from app.models.usuario import Usuario
from app.models.venta import Venta
from app.models.vinilo import Vinilo

__all__ = ["Artista", "Cliente", "DetalleVenta", "Genero", "Usuario", "Venta", "Vinilo"]
