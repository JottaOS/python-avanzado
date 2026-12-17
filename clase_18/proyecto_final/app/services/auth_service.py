from werkzeug.security import check_password_hash

from app.DAOs import usuario_dao
from app.excepciones import ErrorValidacion
from app.models import Usuario


def autenticar(username: str, password: str) -> Usuario:
    usuario = usuario_dao.obtener_por_username(username.strip())
    # Mismo mensaje en ambos casos para no revelar qué usuarios existen
    if usuario is None or not check_password_hash(usuario.password_hash, password):
        raise ErrorValidacion("Usuario o contraseña incorrectos.")
    return usuario


def existe_usuario(id_usuario: int) -> bool:
    return usuario_dao.obtener(id_usuario) is not None
