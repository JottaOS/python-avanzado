from flask import (
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from app.services.vinilo_service import CONDICIONES, ViniloService

bp = Blueprint("vinilos", __name__, url_prefix="/vinilos")
vinilo_service = ViniloService()


def _leer_formulario():
    campos = (
        "titulo",
        "id_artista",
        "id_genero",
        "anio",
        "sello",
        "condicion",
        "precio_venta",
        "stock",
    )
    datos = {campo: request.form.get(campo, "") for campo in campos}
    datos["estado"] = "estado" in request.form
    return datos


def _mostrar_formulario(vinilo, titulo):
    artistas, generos = vinilo_service.obtener_opciones()
    return render_template(
        "vinilos/form.html",
        vinilo=vinilo,
        titulo=titulo,
        artistas=artistas,
        generos=generos,
        condiciones=CONDICIONES,
    )


@bp.get("/")
def lista():
    q = request.args.get("q", "")
    condicion = request.args.get("condicion", "")
    # type=int devuelve None si el filtro está vacío o no es un número
    id_genero = request.args.get("id_genero", type=int)
    precio_max = request.args.get("precio_max", type=int)
    _, generos = vinilo_service.obtener_opciones()
    return render_template(
        "vinilos/lista.html",
        vinilos=vinilo_service.buscar(q, id_genero, condicion, precio_max),
        generos=generos,
        condiciones=CONDICIONES,
        q=q,
        id_genero=id_genero,
        condicion=condicion,
        precio_max=precio_max,
    )


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    vinilo = {"estado": True, "stock": 0}
    if request.method == "POST":
        vinilo = _leer_formulario()
        try:
            vinilo_service.crear_vinilo(vinilo)
            flash("Vinilo creado.", "success")
            return redirect(url_for("vinilos.lista"))
        except ValueError as error:
            flash(str(error), "danger")
    return _mostrar_formulario(vinilo, "Nuevo vinilo")


@bp.route("/<int:id_vinilo>/editar", methods=["GET", "POST"])
def editar(id_vinilo):
    vinilo = vinilo_service.obtener(id_vinilo)
    if vinilo is None:
        abort(404)
    if request.method == "POST":
        vinilo = _leer_formulario()
        try:
            vinilo_service.editar_vinilo(id_vinilo, vinilo)
            flash("Vinilo actualizado.", "success")
            return redirect(url_for("vinilos.lista"))
        except ValueError as error:
            flash(str(error), "danger")
    return _mostrar_formulario(vinilo, "Editar vinilo")


@bp.post("/<int:id_vinilo>/eliminar")
def eliminar(id_vinilo):
    try:
        vinilo_service.eliminar_vinilo(id_vinilo)
        flash("Vinilo eliminado.", "success")
    except ValueError as error:
        flash(str(error), "danger")
    return redirect(url_for("vinilos.lista"))
