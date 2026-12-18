from flask import Blueprint, render_template

from app.services.inicio_service import InicioService

bp = Blueprint("index", __name__)
inicio_service = InicioService()


@bp.get("/")
def inicio():
    return render_template("index.html", **inicio_service.resumen())
