from datetime import date

from flask import (
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from app.services.venta_service import VentaService

bp = Blueprint("ventas", __name__, url_prefix="/ventas")
venta_service = VentaService()


def _leer_fecha(nombre: str):
    try:
        return date.fromisoformat(request.args.get(nombre, ""))
    except ValueError:
        return None


def _leer_formulario():
    filas = zip(
        request.form.getlist("id_vinilo"),
        request.form.getlist("cantidad"),
        request.form.getlist("descuento"),
        strict=False,
    )
    return {
        "id_cliente": request.form.get("id_cliente", type=int),
        "lineas": [
            {"id_vinilo": id_vinilo, "cantidad": cantidad, "descuento": descuento}
            for id_vinilo, cantidad, descuento in filas
        ],
    }


@bp.get("/")
def lista():
    q = request.args.get("q", "")
    id_cliente = request.args.get("id_cliente", type=int)
    desde = _leer_fecha("desde")
    hasta = _leer_fecha("hasta")
    try:
        ventas = venta_service.listar(q, id_cliente, desde, hasta)
    except ValueError as error:
        flash(str(error), "danger")
        ventas = []
    return render_template(
        "ventas/lista.html",
        ventas=ventas,
        q=q,
        id_cliente=id_cliente,
        desde=desde,
        hasta=hasta,
    )


@bp.route("/nueva", methods=["GET", "POST"])
def nueva():
    venta = {"lineas": [{"cantidad": 1, "descuento": 0}]}
    if request.method == "POST":
        venta = _leer_formulario()
        try:
            id_venta = venta_service.crear_venta(
                venta["id_cliente"], session["id_usuario"], venta["lineas"]
            )
            flash("Venta registrada.", "success")
            return redirect(url_for("ventas.detalle", id_venta=id_venta))
        except ValueError as error:
            flash(str(error), "danger")
    clientes, vinilos = venta_service.obtener_opciones()
    return render_template(
        "ventas/form.html", venta=venta, clientes=clientes, vinilos=vinilos
    )


@bp.get("/<int:id_venta>")
def detalle(id_venta):
    venta = venta_service.obtener_detalle(id_venta)
    if venta is None:
        abort(404)
    return render_template("ventas/detalle.html", venta=venta)
