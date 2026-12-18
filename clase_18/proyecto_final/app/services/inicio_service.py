from datetime import date

from app.DAOs.venta_dao import VentaDAO
from app.DAOs.vinilo_dao import ViniloDAO
from app.database import SessionLocal

# Con esta cantidad o menos, el vinilo aparece como "stock bajo" en el inicio
LIMITE_STOCK_BAJO = 2


class InicioService:
    def resumen(self) -> dict:
        with SessionLocal() as db:
            cantidad, total = VentaDAO(db).resumen_del_dia(date.today())  # noqa: DTZ011
            return {
                "ventas_hoy": cantidad,
                "total_hoy": total,
                "stock_bajo": ViniloDAO(db).listar_stock_bajo(LIMITE_STOCK_BAJO),
                "limite_stock_bajo": LIMITE_STOCK_BAJO,
            }
