from werkzeug.security import check_password_hash

from app.DAOs.usuario_dao import UsuarioDAO
from app.database import SessionLocal


class UsuarioService:
    def iniciar_sesion(self, username: str, password: str):
        with SessionLocal() as db:
            usuario = UsuarioDAO(db).obtener_por_username(username.strip())
            if usuario and check_password_hash(usuario.password, password):
                return usuario
            raise ValueError("Nombre de usuario o contraseña incorrectos.")

    def obtener(self, id_usuario: int):
        with SessionLocal() as db:
            return UsuarioDAO(db).obtener(id_usuario)
