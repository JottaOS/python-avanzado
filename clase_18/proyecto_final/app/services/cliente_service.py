import re

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.DAOs.cliente_dao import ClienteDAO
from app.database import SessionLocal
from app.models import Cliente

PATRON_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PATRON_TELEFONO = re.compile(r"^\+?[\d\s-]{6,20}$")


class ClienteService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def validar_datos(
        self, db: Session, datos: dict, id_cliente: int | None = None
    ) -> dict:
        campos = {
            "nombre_completo": "nombre completo",
            "documento": "documento",
            "email": "correo electrónico",
            "telefono": "teléfono",
            "direccion": "dirección",
        }
        faltantes = [
            nombre for campo, nombre in campos.items() if not datos[campo].strip()
        ]
        if faltantes:
            raise ValueError(
                f"Complete los campos obligatorios: {', '.join(faltantes)}."
            )

        documento = datos["documento"].strip()
        email = datos["email"].strip()
        telefono = datos["telefono"].strip()

        if not PATRON_EMAIL.match(email):
            raise ValueError("Ingrese un correo electrónico válido.")
        if not PATRON_TELEFONO.match(telefono):
            raise ValueError(
                "El teléfono solo puede tener números, espacios y guiones."
            )
        existente = ClienteDAO(db).obtener_por_documento(documento)
        if existente and existente.id_cliente != id_cliente:
            raise ValueError(f"Ya existe un cliente con el documento {documento}.")

        return {
            "nombre_completo": datos["nombre_completo"].strip(),
            "documento": documento,
            "email": email.lower(),
            "telefono": telefono,
            "direccion": datos["direccion"].strip(),
            "estado": datos["estado"],
        }

    # -----------------------------
    # CREAR CLIENTE
    # -----------------------------
    def crear_cliente(self, datos: dict):
        with SessionLocal() as db:
            cliente = Cliente(**self.validar_datos(db, datos))
            return ClienteDAO(db).crear(cliente)

    # -----------------------------
    # EDITAR CLIENTE
    # -----------------------------
    def editar_cliente(self, id_cliente: int, datos: dict):
        with SessionLocal() as db:
            dao = ClienteDAO(db)
            cliente = dao.obtener(id_cliente)
            if not cliente:
                raise ValueError("Cliente no encontrado.")
            for campo, valor in self.validar_datos(db, datos, id_cliente).items():
                setattr(cliente, campo, valor)
            return dao.editar(cliente)

    # -----------------------------
    # BÚSQUEDA
    # -----------------------------
    def buscar(self, texto: str = "", estado: bool | None = None):
        with SessionLocal() as db:
            return ClienteDAO(db).listar(texto, estado)

    def obtener(self, id_cliente: int):
        with SessionLocal() as db:
            return ClienteDAO(db).obtener(id_cliente)

    # -----------------------------
    # ELIMINAR CLIENTE
    # -----------------------------
    def eliminar_cliente(self, id_cliente: int):
        with SessionLocal() as db:
            dao = ClienteDAO(db)
            cliente = dao.obtener(id_cliente)
            if not cliente:
                raise ValueError("Cliente no encontrado.")
            try:
                return dao.eliminar(cliente)
            except IntegrityError:
                raise ValueError(
                    "No se puede eliminar: el cliente tiene ventas. "
                    "Puede marcarlo como inactivo."
                ) from None
