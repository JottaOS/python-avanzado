from flask import Blueprint, flash, redirect, render_template, request, url_for

from app import api

bp = Blueprint("productos", __name__, url_prefix="/productos")


def _leer_formulario():
    datos = {campo: request.form.get(campo, "") for campo in
             ("codigo", "descripcion", "precio_compra", "precio_venta", "stock")}
    datos["estado"] = "estado" in request.form
    return datos


@bp.get("/")
def lista():
    q = request.args.get("q", "")
    return render_template("productos/lista.html", productos=api.get("/productos", q=q), q=q)


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    producto = {"estado": True, "stock": 0}
    if request.method == "POST":
        producto = _leer_formulario()
        try:
            api.post("/productos", producto)
            flash("Producto creado.", "success")
            return redirect(url_for("productos.lista"))
        except api.ApiError as error:
            flash(str(error), "danger")
    return render_template("productos/form.html", producto=producto, titulo="Nuevo producto")


@bp.route("/<int:id_producto>/editar", methods=["GET", "POST"])
def editar(id_producto):
    producto = api.get(f"/productos/{id_producto}")
    if request.method == "POST":
        producto = _leer_formulario()
        try:
            api.put(f"/productos/{id_producto}", producto)
            flash("Producto actualizado.", "success")
            return redirect(url_for("productos.lista"))
        except api.ApiError as error:
            flash(str(error), "danger")
    return render_template("productos/form.html", producto=producto, titulo="Editar producto")


@bp.post("/<int:id_producto>/eliminar")
def eliminar(id_producto):
    api.delete(f"/productos/{id_producto}")
    flash("Producto eliminado.", "success")
    return redirect(url_for("productos.lista"))
