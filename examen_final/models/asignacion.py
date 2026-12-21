from datetime import date, time

from db import Base
from models.laboratorio import Laboratorio
from models.tipo_actividad import TipoActividad
from models.usuario import Usuario
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Asignacion(Base):
    __tablename__ = "asignaciones"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    laboratorio_id: Mapped[int] = mapped_column(ForeignKey("laboratorios.id"))
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    tipo_actividad_id: Mapped[int] = mapped_column(ForeignKey("tipos_actividad.id"))
    titulo: Mapped[str] = mapped_column(String(150))
    fecha: Mapped[date]
    hora_inicio: Mapped[time]
    hora_fin: Mapped[time]
    cantidad_estudiantes: Mapped[int]

    # cargar relaciones
    usuario: Mapped[Usuario] = relationship(lazy="joined")
    laboratorio: Mapped[Laboratorio] = relationship(lazy="joined")
    tipo_actividad: Mapped[TipoActividad] = relationship(lazy="joined")
