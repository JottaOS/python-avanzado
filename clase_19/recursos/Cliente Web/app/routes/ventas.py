from flask import Blueprint, flash, redirect, render_template, request, url_for

from app import api

bp = Blueprint("ventas", __name__, url_prefix="/ventas")


@bp.get("/")
def lista():
    documento = request.args.get("documento", "")
    fecha = request.args.get("fecha", "")
    ventas = api.get("/ventas", documento=documento, fecha=fecha)
    return render_template("ventas/lista.html", ventas=ventas, documento=documento, fecha=fecha)


@bp.route("/nueva", methods=["GET", "POST"])
def nueva():
    # Solo clientes activos y productos activos con stock
    clientes = [c for c in api.get("/clientes") if c["estado"]]
    productos = [p for p in api.get("/productos") if p["estado"] and p["stock"] > 0]

    if request.method == "POST":
        # Cada producto tiene un campo "cantidad_<id>"; se envían los que tengan cantidad > 0
        lineas = []
        for producto in productos:
            cantidad = request.form.get(f"cantidad_{producto['id_producto']}", "0")
            if cantidad.isdigit() and int(cantidad) > 0:
                lineas.append({"id_producto": producto["id_producto"], "cantidad": int(cantidad)})
        try:
            venta = api.post(
                "/ventas",
                {"id_cliente": request.form.get("id_cliente") or 0, "lineas": lineas},
            )
            flash("Venta registrada.", "success")
            return redirect(url_for("ventas.detalle", id_venta=venta["id_venta"]))
        except api.ApiError as error:
            flash(str(error), "danger")

    return render_template(
        "ventas/form.html",
        clientes=clientes,
        productos=productos,
        id_cliente=request.form.get("id_cliente", ""),
    )


@bp.get("/<int:id_venta>")
def detalle(id_venta):
    return render_template("ventas/detalle.html", venta=api.get(f"/ventas/{id_venta}"))
