from flask import Blueprint, flash, redirect, render_template, request, url_for

from app import api

bp = Blueprint("clientes", __name__, url_prefix="/clientes")


def _leer_formulario():
    datos = {campo: request.form.get(campo, "") for campo in
             ("nombre_completo", "documento", "email", "telefono", "direccion")}
    datos["estado"] = "estado" in request.form
    return datos


@bp.get("/")
def lista():
    q = request.args.get("q", "")
    return render_template("clientes/lista.html", clientes=api.get("/clientes", q=q), q=q)


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    cliente = {"estado": True}
    if request.method == "POST":
        cliente = _leer_formulario()
        try:
            api.post("/clientes", cliente)
            flash("Cliente creado.", "success")
            return redirect(url_for("clientes.lista"))
        except api.ApiError as error:
            flash(str(error), "danger")
    return render_template("clientes/form.html", cliente=cliente, titulo="Nuevo cliente")


@bp.route("/<int:id_cliente>/editar", methods=["GET", "POST"])
def editar(id_cliente):
    cliente = api.get(f"/clientes/{id_cliente}")
    if request.method == "POST":
        cliente = _leer_formulario()
        try:
            api.put(f"/clientes/{id_cliente}", cliente)
            flash("Cliente actualizado.", "success")
            return redirect(url_for("clientes.lista"))
        except api.ApiError as error:
            flash(str(error), "danger")
    return render_template("clientes/form.html", cliente=cliente, titulo="Editar cliente")


@bp.post("/<int:id_cliente>/eliminar")
def eliminar(id_cliente):
    api.delete(f"/clientes/{id_cliente}")
    flash("Cliente eliminado.", "success")
    return redirect(url_for("clientes.lista"))
