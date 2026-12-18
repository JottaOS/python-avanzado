from datetime import date

from app.DAOs.venta_dao import VentaDAO
from app.DAOs.vinilo_dao import ViniloDAO
from app.database import SessionLocal

LIMITE_STOCK_BAJO = 2


class InicioService:
    def resumen(self):
        with SessionLocal() as db:
            ventas_hoy, total_hoy = VentaDAO(db).resumen_del_dia(date.today())  # noqa: DTZ011
            return {
                "ventas_hoy": ventas_hoy,
                "total_hoy": total_hoy,
                "stock_bajo": ViniloDAO(db).listar_stock_bajo(LIMITE_STOCK_BAJO),
                "limite_stock_bajo": LIMITE_STOCK_BAJO,
            }
