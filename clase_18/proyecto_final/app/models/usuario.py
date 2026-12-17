from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import db


class Usuario(db.Model):
    __tablename__ = "usuarios"

    id_usuario: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(80), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
