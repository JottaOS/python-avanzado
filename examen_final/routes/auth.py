from flask import flash, jsonify, redirect, render_template, request, session, url_for
from services import usuario_service

RUTAS_PUBLICAS = ("login", "crear_cuenta", "static")


def exigir_login():
    if request.endpoint is None or request.endpoint in RUTAS_PUBLICAS:
        return None

    id_usuario = session.get("id_usuario")
    if id_usuario:
        return None

    if request.path.startswith("/api") or request.is_json:
        return jsonify({"error": "inicie sesion para continuar"}), 401

    flash("inicie sesino para continuar", "warning")
    return redirect(url_for("login"))


def login():
    if request.method == "POST":
        try:
            usuario = usuario_service.iniciar_sesion(
                request.form.get("correo", ""), request.form.get("password", "")
            )
            session.clear()
            session["usuario_id"] = usuario.id
            session["usuario_nombre"] = usuario.nombre
            session["rol"] = usuario.rol
        except ValueError as error:
            flash(str(error), "danger")

    return render_template("login.html")


def crear_cuenta():
    if request.method == "POST":
        try:
            usuario_service.registrar(
                request.form.get("nombre", ""),
                request.form.get("correo", ""),
                request.form.get("password", ""),
                request.form.get("confirmar_password", ""),
            )
            flash("cuenta creada", "success")

            return redirect(url_for("login"))
        except ValueError as error:
            flash(str(error), "danger")

    return render_template("crear_cuenta.html")


def logout():
    session.clear()
    return redirect(url_for("login"))
