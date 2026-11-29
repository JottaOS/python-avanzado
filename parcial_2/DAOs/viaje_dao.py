from datetime import datetime

from models.destino import Destino
from models.empresa import Empresa
from models.viaje import Viaje
from sqlalchemy import select
from sqlalchemy.orm import Session

"""
Pestaña 3: Administración de Viajes - CRUD (16 pts):
Selector superior para alternar entre Llegada y Salida.
Formulario de alta y edición con validación:
Selección de Empresa y Destino mediante Combobox (ft.Dropdown) poblados desde la base de datos.
Selector de Fecha y Hora (ft.DatePicker / ft.TimePicker o controles equivalentes).
Campos de texto para Número de Viaje y Andén.
Componente de búsqueda por número de viaje y lista interactiva para seleccionar un registro existente, 
cargarlo en el formulario para su edición o proceder a su eliminación.
"""


class ViajeDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(
        self,
        filtro: str = "",
        tipo: str | None = None,
        desde: datetime | None = None,
        hasta: datetime | None = None,
    ):
        stmt = (
            select(Viaje, Empresa, Destino)
            .join(Empresa, Empresa.id == Viaje.empresa_id)
            .join(Destino, Destino.id == Viaje.destino_id)
        )

        if filtro.strip():
            stmt = stmt.where(Viaje.numero_viaje.ilike(f"%{filtro.strip()}%"))
        if tipo is not None:
            stmt = stmt.where(Viaje.tipo == tipo)
        if desde is not None:
            stmt = stmt.where(Viaje.fecha_hora > desde)
        if hasta is not None:
            stmt = stmt.where(Viaje.fecha_hora < hasta)

        stmt = stmt.order_by(Viaje.fecha_hora)
        return self.db.execute(stmt).all()

    def obtener_por_numero(self, numero_viaje: str):
        stmt = select(Viaje).where(Viaje.numero_viaje == numero_viaje)
        return self.db.execute(stmt).scalars().first()

    def obtener(self, viaje_id: str):
        return self.db.get(Viaje, viaje_id)

    def crear(self, viaje: Viaje):
        self.db.add(viaje)
        self.db.commit()
        self.db.refresh(viaje)
        return viaje

    def editar(self, viaje: Viaje):
        self.db.commit()
        self.db.refresh(viaje)
        return viaje

    def eliminar(self, viaje: Viaje):
        self.db.delete(viaje)
        self.db.commit()
        return viaje
