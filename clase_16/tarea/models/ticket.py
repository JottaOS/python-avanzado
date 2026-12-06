from datetime import date

from database.config import Base
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column


class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    evento: Mapped[str] = mapped_column(String(100))
    asistente: Mapped[str] = mapped_column(String(50))
    fecha_evento: Mapped[date] = mapped_column()

    def to_dict(self):
        return {
            "id": self.id,
            "evento": self.evento,
            "asistente": self.asistente,
            "fecha_evento": self.fecha_evento.isoformat(),
        }
