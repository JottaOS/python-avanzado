from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.DAOs.artista_dao import ArtistaDAO
from app.database import SessionLocal
from app.models import Artista


class ArtistaService:
    # -----------------------------
    # VALIDACIONES DE NEGOCIO
    # -----------------------------
    def validar_datos(
        self, db: Session, datos: dict, id_artista: int | None = None
    ) -> dict:
        campos = {"nombre": "nombre", "pais": "país"}
        faltantes = [
            nombre for campo, nombre in campos.items() if not datos[campo].strip()
        ]
        if faltantes:
            raise ValueError(
                f"Complete los campos obligatorios: {', '.join(faltantes)}."
            )

        nombre = datos["nombre"].strip()
        existente = ArtistaDAO(db).obtener_por_nombre(nombre)
        if existente and existente.id_artista != id_artista:
            raise ValueError(f"Ya existe el artista {nombre}.")
        return {"nombre": nombre, "pais": datos["pais"].strip()}

    # -----------------------------
    # CREAR ARTISTA
    # -----------------------------
    def crear_artista(self, datos: dict):
        with SessionLocal() as db:
            artista = Artista(**self.validar_datos(db, datos))
            return ArtistaDAO(db).crear(artista)

    # -----------------------------
    # EDITAR ARTISTA
    # -----------------------------
    def editar_artista(self, id_artista: int, datos: dict):
        with SessionLocal() as db:
            dao = ArtistaDAO(db)
            artista = dao.obtener(id_artista)
            if not artista:
                raise ValueError("Artista no encontrado.")
            for campo, valor in self.validar_datos(db, datos, id_artista).items():
                setattr(artista, campo, valor)
            return dao.editar(artista)

    # -----------------------------
    # BÚSQUEDA
    # -----------------------------
    def buscar(self, texto: str = ""):
        with SessionLocal() as db:
            return ArtistaDAO(db).listar_con_cantidad(texto)

    def obtener(self, id_artista: int):
        with SessionLocal() as db:
            return ArtistaDAO(db).obtener(id_artista)

    # -----------------------------
    # ELIMINAR ARTISTA
    # -----------------------------
    def eliminar_artista(self, id_artista: int):
        with SessionLocal() as db:
            dao = ArtistaDAO(db)
            artista = dao.obtener(id_artista)
            if not artista:
                raise ValueError("Artista no encontrado.")
            try:
                return dao.eliminar(artista)
            except IntegrityError:
                raise ValueError(
                    "No se puede eliminar: el artista tiene vinilos."
                ) from None
