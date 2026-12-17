from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from app.services.usuario_service import UsuarioService

bp = Blueprint("auth", __name__)
usuario_service = UsuarioService()

RUTAS_PUBLICAS = ("auth.login", "static")


# Se ejecuta antes de cada petición (registrada en main.py)
def exigir_login():
    if request.endpoint is None or request.endpoint in RUTAS_PUBLICAS:
        return None
    id_usuario = session.get("id_usuario")
    if id_usuario is None or usuario_service.obtener(id_usuario) is None:
        session.clear()
        flash("Inicie sesión para continuar.", "warning")
        return redirect(url_for("auth.login"))
    return None


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        try:
            usuario = usuario_service.iniciar_sesion(username, password)
            session.clear()
            session["id_usuario"] = usuario.id_usuario
            session["username"] = usuario.username
            return redirect(url_for("index.inicio"))
        except ValueError as error:
            flash(str(error), "danger")
    return render_template("auth/login.html")


@bp.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
