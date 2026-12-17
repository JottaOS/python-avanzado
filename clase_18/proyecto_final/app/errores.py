from flask import Flask, current_app, render_template
from sqlalchemy.exc import SQLAlchemyError

from app.database import db
from app.excepciones import NoEncontrado


def _pagina(codigo: int, mensaje: str):
    return render_template("error.html", codigo=codigo, mensaje=mensaje), codigo


def registrar(app: Flask) -> None:
    @app.errorhandler(NoEncontrado)
    def registro_no_encontrado(error):
        return _pagina(404, str(error))

    @app.errorhandler(404)
    def pagina_no_encontrada(_error):
        return _pagina(404, "La página no existe.")

    @app.errorhandler(SQLAlchemyError)
    def error_de_base(error):
        db.session.rollback()
        current_app.logger.error("Error de base de datos", exc_info=error)
        return _pagina(
            500, "Error de base de datos. Verificá que ejecutaste init_db.py."
        )

    @app.errorhandler(500)
    def error_interno(_error):
        return _pagina(500, "Ocurrió un error inesperado.")
