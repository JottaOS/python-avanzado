from db import SessionLocal
from models.usuario import Usuario
from sqlalchemy import select
from werkzeug.security import check_password_hash, generate_password_hash


def registrar(nombre: str, correo: str, password: str, confirmar: str) -> None:
    nombre, correo = nombre.strip(), correo.strip().lower()

    if not nombre or not correo or not password:
        raise ValueError("complete todos los campos")

    with SessionLocal() as db:
        if db.scalars(select(Usuario).where(Usuario.correo == correo)).first():
            raise ValueError("Usuario con ese correo ya existe")

        db.add(
            Usuario(
                nombre=nombre,
                correo=correo,
                password=generate_password_hash(password),
                rol="docente",
            )
        )


def iniciar_sesion(correo: str, password: str) -> Usuario:
    with SessionLocal() as db:
        usuario = db.scalars(
            select(Usuario).where(Usuario.correo == correo.strip().lower())
        ).first()

        if usuario and check_password_hash(usuario.password_hash, password):
            return usuario

        raise ValueError("Correo o contraseña incorrectos")
