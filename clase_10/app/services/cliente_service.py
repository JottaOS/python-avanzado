from datetime import date

from DAOs.cliente_dao import ClienteDAO
from database.config import SessionLocal
from models import Cliente


class ClienteService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def validar_fecha_registro(self, fecha: date):

        hoy = date.today()  # noqa: DTZ011
        if fecha.year < hoy.year:
            raise ValueError("No se permiten clientes registrados en años anteriores.")

    def validar_nombre(self, nombre_completo: str):
        if not nombre_completo or not nombre_completo.strip():
            raise ValueError("El nombre completo es obligatorio.")

    def validar_documento(self, documento: str):
        if not documento or not documento.strip():
            raise ValueError("El documento es obligatorio.")

    def validar_email(self, email: str):
        if not email or "@" not in email:
            raise ValueError("El correo electrónico no es válido.")

    # -----------------------------
    # CREAR CLIENTE
    # -----------------------------
    def crear_cliente(
        self, nombre_completo, documento, email, telefono, direccion, fecha
    ):
        self.validar_fecha_registro(fecha)
        self.validar_nombre(nombre_completo)
        self.validar_documento(documento)
        self.validar_email(email)

        c = Cliente(
            nombre_completo=nombre_completo,
            documento=documento,
            email=email,
            telefono=telefono,
            direccion=direccion,
            estado=True,
            fecha_registro=fecha,
        )
        with SessionLocal() as db:
            return ClienteDAO(db).crear(c)

    # -----------------------------
    # EDITAR CLIENTE
    # -----------------------------
    def editar_cliente(
        self,
        id_cliente,
        nombre_completo,
        documento,
        email,
        telefono,
        direccion,
        fecha,
    ):
        self.validar_fecha_registro(fecha)
        self.validar_nombre(nombre_completo)
        self.validar_documento(documento)
        self.validar_email(email)

        with SessionLocal() as db:
            dao = ClienteDAO(db)
            cliente = dao.obtener(id_cliente)
            if not cliente:
                raise ValueError("Cliente no encontrado.")
            cliente.nombre_completo = nombre_completo
            cliente.documento = documento
            cliente.email = email
            cliente.telefono = telefono
            cliente.direccion = direccion
            cliente.fecha_registro = fecha

            return dao.editar(cliente)

    # -----------------------------
    # BÚSQUEDA
    # -----------------------------
    def buscar(self, texto: str):
        with SessionLocal() as db:
            return ClienteDAO(db).listar(texto)

    # -----------------------------
    # ELIMINAR CLIENTE
    # -----------------------------
    def eliminar_cliente(self, id_cliente):
        with SessionLocal() as db:
            dao = ClienteDAO(db)
            cliente = dao.obtener(id_cliente)
            if not cliente:
                raise ValueError("Cliente no encontrado.")
            return dao.eliminar(cliente)
