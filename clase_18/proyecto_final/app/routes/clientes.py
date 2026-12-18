from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from app.services.cliente_service import ClienteService

bp = Blueprint("clientes", __name__, url_prefix="/clientes")
cliente_service = ClienteService()

# Valor del filtro en la URL -> valor de la columna estado
ESTADOS = {"activos": True, "inactivos": False}


def _leer_formulario():
    campos = ("nombre_completo", "documento", "email", "telefono", "direccion")
    datos = {campo: request.form.get(campo, "") for campo in campos}
    datos["estado"] = "estado" in request.form
    return datos


@bp.get("/")
def lista():
    q = request.args.get("q", "")
    estado = request.args.get("estado", "")
    return render_template(
        "clientes/lista.html",
        clientes=cliente_service.buscar(q, ESTADOS.get(estado)),
        q=q,
        estado=estado,
    )


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    cliente = {"estado": True}
    if request.method == "POST":
        cliente = _leer_formulario()
        try:
            cliente_service.crear_cliente(cliente)
            flash("Cliente creado.", "success")
            return redirect(url_for("clientes.lista"))
        except ValueError as error:
            flash(str(error), "danger")
    return render_template(
        "clientes/form.html", cliente=cliente, titulo="Nuevo cliente"
    )


@bp.route("/<int:id_cliente>/editar", methods=["GET", "POST"])
def editar(id_cliente):
    cliente = cliente_service.obtener(id_cliente)
    if cliente is None:
        abort(404)
    if request.method == "POST":
        cliente = _leer_formulario()
        try:
            cliente_service.editar_cliente(id_cliente, cliente)
            flash("Cliente actualizado.", "success")
            return redirect(url_for("clientes.lista"))
        except ValueError as error:
            flash(str(error), "danger")
    return render_template(
        "clientes/form.html", cliente=cliente, titulo="Editar cliente"
    )


@bp.post("/<int:id_cliente>/eliminar")
def eliminar(id_cliente):
    try:
        cliente_service.eliminar_cliente(id_cliente)
        flash("Cliente eliminado.", "success")
    except ValueError as error:
        flash(str(error), "danger")
    return redirect(url_for("clientes.lista"))
