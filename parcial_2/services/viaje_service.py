from datetime import date, datetime, time, timedelta

from DAOs.destino_dao import DestinoDAO
from DAOs.empresa_dao import EmpresaDAO
from DAOs.viaje_dao import ViajeDAO
from database.config import SessionLocal
from models.viaje import Viaje


class ViajeService:
    def validar_datos(
        self,
        numero_viaje: str,
        tipo: str,
        fecha_hora: datetime,
        anden: str,
        empresa_id: int,
        destino_id: int,
    ):
        if not numero_viaje or not numero_viaje.strip():
            raise ValueError("El núimero de viaje es obligatorio")
        if tipo not in ("SALIDA", "LLEGADA"):
            raise ValueError("El tipo debe ser SALIDA o LLEGADA")
        if fecha_hora is None:
            raise ValueError("La fecha y hora es obligatoria")
        if not anden or not anden.strip():
            raise ValueError("El anden es obligatorio")
        if not empresa_id:
            raise ValueError("Seleccione una empresa")
        if not destino_id:
            raise ValueError("Seleccione un destino")

    def _pendientes_hoy(self, tipo: str):
        ahora = datetime.now()  # noqa: DTZ005
        mañana = datetime.combine(date.today() + timedelta(days=1), time.min)  # noqa: DTZ011
        with SessionLocal() as db:
            return ViajeDAO(db).listar(tipo=tipo, desde=ahora, hasta=mañana)

    def salidas_pendientes(self):
        return self._pendientes_hoy("SALIDA")

    def llegadas_pendientes(self):
        return self._pendientes_hoy("LLEGADA")

    def empresas(self):
        with SessionLocal() as db:
            return EmpresaDAO(db).listar()

    def destinos(self):
        with SessionLocal() as db:
            return DestinoDAO(db).listar()

    def buscar(self, texto: str = "", tipo: str | None = None):
        with SessionLocal() as db:
            return ViajeDAO(db).listar(filtro=texto, tipo=tipo)

    def buscar_por_numero(self, numero_viaje: str):
        with SessionLocal() as db:
            return ViajeDAO(db).obtener_por_numero(numero_viaje)

    def crear_viaje(
        self,
        numero_viaje: str,
        tipo: str,
        fecha_hora: datetime,
        anden: str,
        empresa_id: int,
        destino_id: int,
    ):
        self.validar_datos(
            numero_viaje,
            tipo,
            fecha_hora,
            anden,
            empresa_id,
            destino_id,
        )
        with SessionLocal() as db:
            dao = ViajeDAO(db)
            if dao.obtener_por_numero(numero_viaje.strip()):
                raise ValueError("Ya existe un viaje con ese número")

            viaje = Viaje(
                numero_viaje=numero_viaje.strip(),
                tipo=tipo,
                fecha_hora=fecha_hora,
                anden=anden.strip(),
                empresa_id=empresa_id,
                destino_id=destino_id,
            )

            return dao.crear(viaje)

    def editar_viaje(
        self,
        id_viaje: str,
        numero_viaje: str,
        tipo: str,
        fecha_hora: datetime,
        anden: str,
        empresa_id: int,
        destino_id: int,
    ):
        self.validar_datos(
            numero_viaje,
            tipo,
            fecha_hora,
            anden,
            empresa_id,
            destino_id,
        )

        with SessionLocal() as db:
            dao = ViajeDAO(db)
            viaje = dao.obtener(id_viaje)
            if not viaje:
                raise ValueError("Viaje no encontrado")

            existente = dao.obtener_por_numero(numero_viaje.strip())
            if existente and existente.id != id_viaje:
                raise ValueError("Ya existe un viaje con ese número")

            viaje.numero_viaje = numero_viaje.strip()
            viaje.tipo = tipo
            viaje.fecha_hora = fecha_hora
            viaje.anden = anden.strip()
            viaje.empresa_id = empresa_id
            viaje.destino_id = destino_id

            return dao.editar(viaje)

    def eliminar_viaje(self, id_viaje: str):
        with SessionLocal() as db:
            dao = ViajeDAO(db)
            viaje = dao.obtener(id_viaje)
            if not viaje:
                raise ValueError("Viaje no encontrado")

            dao.eliminar(viaje)
