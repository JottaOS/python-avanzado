from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.DAOs.genero_dao import GeneroDAO
from app.database import SessionLocal
from app.models import Genero
from app.services.validaciones import texto


class GeneroService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def validar_datos(
        self, db: Session, datos: dict, id_genero: int | None = None
    ) -> dict:
        nombre = texto(datos, "nombre", "nombre", 80)
        existente = GeneroDAO(db).obtener_por_nombre(nombre)
        if existente and existente.id_genero != id_genero:
            raise ValueError(f"Ya existe el género «{nombre}».")
        return {"nombre": nombre}

    # -----------------------------
    # CRUD
    # -----------------------------
    def crear_genero(self, datos: dict):
        with SessionLocal() as db:
            genero = Genero(**self.validar_datos(db, datos))
            try:
                return GeneroDAO(db).crear(genero)
            except IntegrityError:
                raise ValueError("Ya existe un género con ese nombre.") from None

    def editar_genero(self, id_genero: int, datos: dict):
        with SessionLocal() as db:
            dao = GeneroDAO(db)
            genero = dao.obtener(id_genero)
            if not genero:
                raise ValueError("Género no encontrado.")
            for campo, valor in self.validar_datos(db, datos, id_genero).items():
                setattr(genero, campo, valor)
            try:
                return dao.editar(genero)
            except IntegrityError:
                raise ValueError("Ya existe un género con ese nombre.") from None

    def eliminar_genero(self, id_genero: int):
        with SessionLocal() as db:
            dao = GeneroDAO(db)
            genero = dao.obtener(id_genero)
            if not genero:
                raise ValueError("Género no encontrado.")
            if dao.contar_vinilos(id_genero):
                raise ValueError("No se puede eliminar: hay vinilos de este género.")
            try:
                return dao.eliminar(genero)
            except IntegrityError:
                raise ValueError(
                    "No se puede eliminar: el género está en uso."
                ) from None

    # -----------------------------
    # CONSULTAS
    # -----------------------------
    def buscar(self, texto_busqueda: str = ""):
        with SessionLocal() as db:
            return GeneroDAO(db).listar_con_cantidad(texto_busqueda)

    def obtener(self, id_genero: int):
        with SessionLocal() as db:
            return GeneroDAO(db).obtener(id_genero)
