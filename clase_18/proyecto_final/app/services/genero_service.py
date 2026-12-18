from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.DAOs.genero_dao import GeneroDAO
from app.database import SessionLocal
from app.models import Genero


class GeneroService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def validar_datos(
        self, db: Session, datos: dict, id_genero: int | None = None
    ) -> dict:
        nombre = datos["nombre"].strip()
        if not nombre:
            raise ValueError("Complete los campos obligatorios: nombre.")
        existente = GeneroDAO(db).obtener_por_nombre(nombre)
        if existente and existente.id_genero != id_genero:
            raise ValueError(f"Ya existe el género {nombre}.")
        return {"nombre": nombre}

    # -----------------------------
    # CREAR GÉNERO
    # -----------------------------
    def crear_genero(self, datos: dict):
        with SessionLocal() as db:
            genero = Genero(**self.validar_datos(db, datos))
            return GeneroDAO(db).crear(genero)

    # -----------------------------
    # EDITAR GÉNERO
    # -----------------------------
    def editar_genero(self, id_genero: int, datos: dict):
        with SessionLocal() as db:
            dao = GeneroDAO(db)
            genero = dao.obtener(id_genero)
            if not genero:
                raise ValueError("Género no encontrado.")
            for campo, valor in self.validar_datos(db, datos, id_genero).items():
                setattr(genero, campo, valor)
            return dao.editar(genero)

    # -----------------------------
    # BÚSQUEDA
    # -----------------------------
    def buscar(self, texto: str = ""):
        with SessionLocal() as db:
            return GeneroDAO(db).listar_con_cantidad(texto)

    def obtener(self, id_genero: int):
        with SessionLocal() as db:
            return GeneroDAO(db).obtener(id_genero)

    # -----------------------------
    # ELIMINAR GÉNERO
    # -----------------------------
    def eliminar_genero(self, id_genero: int):
        with SessionLocal() as db:
            dao = GeneroDAO(db)
            genero = dao.obtener(id_genero)
            if not genero:
                raise ValueError("Género no encontrado.")
            try:
                return dao.eliminar(genero)
            except IntegrityError:
                raise ValueError(
                    "No se puede eliminar: hay vinilos de este género."
                ) from None
