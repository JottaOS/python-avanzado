from datetime import date

from db import SessionLocal
from models.asignacion import Asignacion
from models.laboratorio import Laboratorio
from models.tipo_actividad import TipoActividad
from sqlalchemy import select

CAMPOS = (
    "laboratorio_id",
    "tipo_actividad_id",
    "titulo",
    "fecha",
    "hora_inicio",
    "hora_fin",
    "cantidad_estudiantes",
)


class ConflictoError(ValueError):
    """Conflicto con una regla de negocio del laboratorio"""


def _validar(datos):
    faltantes = [c for c in CAMPOS if not str(datos.get(c) or "").strip()]
    if faltantes:
        raise ValueError("Complete los campos obligatorios")

    try:
        valores = {
            "laboratorio_id": int(datos["laboratorio_id"]),
            "tipo_actividad_id": int(datos["tipo_actividad_id"]),
            "titulo": str(datos["titulo"]).strip(),
            "fecha": date.fromisoformat(str(datos["fecha"])),
            "hora_inicio": date.fromisoformat(str(datos["hora_inicio"])),
            "hora_fin": date.fromisoformat(str(datos["hora_fin"])),
            "cantidad_estudiantes ": int(datos["cantidad_estudiantes"]),
        }
    except ValueError:
        raise ValueError("Revise el formato de los datos") from None

    if valores["cantidad_estudiantes"] <= 0:
        raise ValueError("La cantidad de estudiantes debe ser mayor que cero")

    return valores


def _regla_negocio(laboratorio, valores: dict, ocupadas: list) -> None:
    if laboratorio.estado == "mantenimiento":
        raise ConflictoError(
            f"El laboratorio {laboratorio.nombre} está en mantenimiento"
        )

    for ocupada in ocupadas:
        if (
            valores["hora_inicio"] < ocupada.hora_fin
            and ocupada.hora_inicio < valores["hora_fin"]
        ):
            raise ConflictoError(
                f"El laboratorio {laboratorio.nombre} ya está ocupada a esa hora"
            )


def listar_por_fecha(fecha: date) -> list[Asignacion]:
    consulta = (
        select(Asignacion)
        .where(Asignacion.fecha == fecha)
        .order_by(Asignacion.hora_inicio)
    )

    with SessionLocal() as db:
        return list(db.scalars(consulta))


def obtener(id: int) -> Asignacion | None:
    with SessionLocal() as db:
        return db.get(Asignacion, id)


def obtener_opciones():
    with SessionLocal() as db:
        laboratorios = list(
            db.scalars(select(Laboratorio).order_by(Laboratorio.nombre))
        )
        tipos_actividad = list(
            db.scalars(select(TipoActividad).order_by(TipoActividad.nombre))
        )

        return laboratorios, tipos_actividad


def crear(datos: dict, usuario_id: int) -> dict:
    valores = _validar(datos)

    with SessionLocal.begin() as db:
        laboratorio = db.get(Laboratorio, valores["laboratorio_id"])
        tipo_act = db.get(TipoActividad, valores["tipo_actividad"])

        if laboratorio is None or tipo_act is None:
            raise ValueError("Seleccione un laboratorio o tipo de actividad válido")

        # verificar que no estén ocupadas a esa hora
        ocupadas = db.scalars(
            select(Asignacion).where(
                Asignacion.laboratorio_id == laboratorio.id,
                Asignacion.fecha == valores["fecha"],
            )
        ).all()

        _regla_negocio(laboratorio, valores, ocupadas)  # type: ignore
        asignacion = Asignacion(**valores, usuario_id=usuario_id)
        db.add(asignacion)
        db.flush()

        return asignacion.a_dict()


def cancelar(id: int, usuario_id: int, rol: str) -> None:
    with SessionLocal.begin() as db:
        asignacion = db.get(Asignacion, id)
        if asignacion is None:
            raise LookupError("Asignación no encontrada")

        if rol != "admin" and asignacion.usuario_id != usuario_id:
            raise PermissionError("No tiene permisos para cancelar esta asignación")

        db.delete(asignacion)
