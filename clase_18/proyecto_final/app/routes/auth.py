from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from app.excepciones import ErrorValidacion
from app.services import auth_service

bp = Blueprint("auth", __name__)

ENDPOINTS_PUBLICOS = {"auth.login", "static"}


def exigir_login():
    """Se ejecuta antes de cada petición (registrada en create_app)."""
    if request.endpoint is None or request.endpoint in ENDPOINTS_PUBLICOS:
        return None
    id_usuario = session.get("id_usuario")
    if id_usuario is None or not auth_service.existe_usuario(id_usuario):
        session.clear()
        flash("Iniciá sesión para continuar.", "warning")
        return redirect(url_for("auth.login"))
    return None


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        try:
            usuario = auth_service.autenticar(
                request.form.get("username", ""), request.form.get("password", "")
            )
        except ErrorValidacion as error:
            flash(str(error), "danger")
            return render_template("auth/login.html"), 401
        session.clear()
        session["id_usuario"] = usuario.id_usuario
        session["username"] = usuario.username
        return redirect(url_for("inicio.index"))
    return render_template("auth/login.html")


@bp.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
