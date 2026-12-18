from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.DAOs.artista_dao import ArtistaDAO
from app.database import SessionLocal
from app.models import Artista
from app.services.validaciones import texto


class ArtistaService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def validar_datos(
        self, db: Session, datos: dict, id_artista: int | None = None
    ) -> dict:
        nombre = texto(datos, "nombre", "nombre", 120)
        pais = texto(datos, "pais", "país", 80)
        existente = ArtistaDAO(db).obtener_por_nombre(nombre)
        if existente and existente.id_artista != id_artista:
            raise ValueError(f"Ya existe el artista «{nombre}».")
        return {"nombre": nombre, "pais": pais}

    # -----------------------------
    # CRUD
    # -----------------------------
    def crear_artista(self, datos: dict):
        with SessionLocal() as db:
            artista = Artista(**self.validar_datos(db, datos))
            try:
                return ArtistaDAO(db).crear(artista)
            except IntegrityError:
                raise ValueError("Ya existe un artista con ese nombre.") from None

    def editar_artista(self, id_artista: int, datos: dict):
        with SessionLocal() as db:
            dao = ArtistaDAO(db)
            artista = dao.obtener(id_artista)
            if not artista:
                raise ValueError("Artista no encontrado.")
            for campo, valor in self.validar_datos(db, datos, id_artista).items():
                setattr(artista, campo, valor)
            try:
                return dao.editar(artista)
            except IntegrityError:
                raise ValueError("Ya existe un artista con ese nombre.") from None

    def eliminar_artista(self, id_artista: int):
        with SessionLocal() as db:
            dao = ArtistaDAO(db)
            artista = dao.obtener(id_artista)
            if not artista:
                raise ValueError("Artista no encontrado.")
            if dao.contar_vinilos(id_artista):
                raise ValueError("No se puede eliminar: el artista tiene vinilos.")
            try:
                return dao.eliminar(artista)
            except IntegrityError:
                raise ValueError(
                    "No se puede eliminar: el artista está en uso."
                ) from None

    # -----------------------------
    # CONSULTAS
    # -----------------------------
    def buscar(self, texto_busqueda: str = ""):
        with SessionLocal() as db:
            return ArtistaDAO(db).listar_con_cantidad(texto_busqueda)

    def obtener(self, id_artista: int):
        with SessionLocal() as db:
            return ArtistaDAO(db).obtener(id_artista)
