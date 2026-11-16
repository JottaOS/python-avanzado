from enum import Enum

from database.config import Base
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column


class MoveType(Enum):
    NORMAL = "NORMAL"
    SPECIAL = "SPECIAL"
    SUPER = "SUPER"
    THROW = "THROW"


class Move(Base):
    __tablename__ = "move"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    id_character: Mapped[int] = mapped_column(
        ForeignKey("character.id"), nullable=False
    )
    name: Mapped[str] = mapped_column(String(100))
    type: Mapped[MoveType]
    command: Mapped[str] = mapped_column(String(100))
    damage: Mapped[int]
    startup_frames: Mapped[int]
