import re

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.DAOs.cliente_dao import ClienteDAO
from app.database import SessionLocal
from app.models import Cliente
from app.services.validaciones import texto

# Formato básico: algo@algo.dominio, sin espacios
PATRON_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PATRON_TELEFONO = re.compile(r"^\+?[\d\s-]{6,20}$")


class ClienteService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def validar_datos(
        self, db: Session, datos: dict, id_cliente: int | None = None
    ) -> dict:
        nombre = texto(datos, "nombre_completo", "nombre completo", 200)
        documento = texto(datos, "documento", "documento", 50)
        email = texto(datos, "email", "email", 100)
        telefono = texto(datos, "telefono", "teléfono", 20)
        direccion = texto(datos, "direccion", "dirección", 200)

        if not PATRON_EMAIL.match(email):
            raise ValueError("Ingrese un email válido.")
        if not PATRON_TELEFONO.match(telefono):
            raise ValueError(
                "El teléfono solo puede tener números, espacios y guiones."
            )
        existente = ClienteDAO(db).obtener_por_documento(documento)
        if existente and existente.id_cliente != id_cliente:
            raise ValueError(f"Ya existe un cliente con el documento {documento}.")

        return {
            "nombre_completo": nombre,
            "documento": documento,
            "email": email.lower(),
            "telefono": telefono,
            "direccion": direccion,
            "estado": datos["estado"],
        }

    # -----------------------------
    # CRUD
    # -----------------------------
    def crear_cliente(self, datos: dict):
        with SessionLocal() as db:
            cliente = Cliente(**self.validar_datos(db, datos))
            try:
                return ClienteDAO(db).crear(cliente)
            except IntegrityError:
                raise ValueError("Ya existe un cliente con ese documento.") from None

    def editar_cliente(self, id_cliente: int, datos: dict):
        with SessionLocal() as db:
            dao = ClienteDAO(db)
            cliente = dao.obtener(id_cliente)
            if not cliente:
                raise ValueError("Cliente no encontrado.")
            for campo, valor in self.validar_datos(db, datos, id_cliente).items():
                setattr(cliente, campo, valor)
            try:
                return dao.editar(cliente)
            except IntegrityError:
                raise ValueError("Ya existe un cliente con ese documento.") from None

    def eliminar_cliente(self, id_cliente: int):
        with SessionLocal() as db:
            dao = ClienteDAO(db)
            cliente = dao.obtener(id_cliente)
            if not cliente:
                raise ValueError("Cliente no encontrado.")
            mensaje = (
                "No se puede eliminar: el cliente tiene ventas. "
                "Puede marcarlo como inactivo."
            )
            if dao.contar_ventas(id_cliente):
                raise ValueError(mensaje)
            try:
                return dao.eliminar(cliente)
            except IntegrityError:
                raise ValueError(mensaje) from None

    # -----------------------------
    # CONSULTAS
    # -----------------------------
    def buscar(self, texto_busqueda: str = "", estado: bool | None = None):
        with SessionLocal() as db:
            return ClienteDAO(db).listar(texto_busqueda, estado)

    def obtener(self, id_cliente: int):
        with SessionLocal() as db:
            return ClienteDAO(db).obtener(id_cliente)
