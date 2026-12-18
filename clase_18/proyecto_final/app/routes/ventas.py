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


def _fecha(nombre: str) -> date | None:
    """Lee una fecha AAAA-MM-DD de la URL; devuelve None si falta o es inválida."""
    try:
        return date.fromisoformat(request.args.get(nombre, ""))
    except ValueError:
        return None


def _leer_formulario():
    # Cada fila del formulario envía los tres campos con el mismo nombre
    filas = zip(
        request.form.getlist("id_vinilo"),
        request.form.getlist("cantidad"),
        request.form.getlist("descuento"),
        strict=False,
    )
    return {
        "id_cliente": request.form.get("id_cliente", ""),
        "items": [{"id_vinilo": v, "cantidad": c, "descuento": d} for v, c, d in filas],
    }


@bp.get("/")
def lista():
    q = request.args.get("q", "")
    id_cliente = request.args.get("id_cliente", type=int)
    desde, hasta = _fecha("desde"), _fecha("hasta")
    try:
        ventas = venta_service.buscar(q, id_cliente, desde, hasta)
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
    datos = {"id_cliente": "", "items": [{"cantidad": 1, "descuento": 0}]}
    if request.method == "POST":
        datos = _leer_formulario()
        try:
            venta = venta_service.registrar_venta(session["id_usuario"], datos)
            flash("Venta registrada.", "success")
            return redirect(url_for("ventas.detalle", id_venta=venta.id_venta))
        except ValueError as error:
            flash(str(error), "danger")
    clientes, vinilos = venta_service.obtener_opciones()
    return render_template(
        "ventas/form.html", datos=datos, clientes=clientes, vinilos=vinilos
    )


@bp.get("/<int:id_venta>")
def detalle(id_venta):
    venta = venta_service.obtener(id_venta)
    if venta is None:
        abort(404)
    return render_template("ventas/detalle.html", venta=venta)
