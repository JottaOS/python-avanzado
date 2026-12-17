from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.excepciones import ErrorValidacion
from app.models.vinilo import CONDICIONES
from app.services import vinilo_service

bp = Blueprint("vinilos", __name__, url_prefix="/vinilos")


def _formulario(vinilo, titulo: str, codigo: int = 200):
    artistas, generos = vinilo_service.opciones_formulario()
    pagina = render_template(
        "vinilos/form.html",
        vinilo=vinilo,
        titulo=titulo,
        artistas=artistas,
        generos=generos,
        condiciones=CONDICIONES,
    )
    return pagina, codigo


@bp.get("/")
def lista():
    # type=int devuelve None si el filtro está vacío o no es un número
    filtros = {
        "texto_busqueda": request.args.get("q", ""),
        "id_genero": request.args.get("id_genero", type=int),
        "condicion": request.args.get("condicion", ""),
        "precio_max": request.args.get("precio_max", type=int),
    }
    _, generos = vinilo_service.opciones_formulario()
    return render_template(
        "vinilos/lista.html",
        vinilos=vinilo_service.listar(**filtros),
        filtros=filtros,
        generos=generos,
        condiciones=CONDICIONES,
    )


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        datos = request.form.to_dict()
        try:
            vinilo_service.crear(datos)
        except ErrorValidacion as error:
            flash(str(error), "danger")
            return _formulario(datos, "Nuevo vinilo", 400)
        flash("Vinilo creado.", "success")
        return redirect(url_for("vinilos.lista"))
    return _formulario({"activo": True, "stock": 0}, "Nuevo vinilo")


@bp.route("/<int:id_vinilo>/editar", methods=["GET", "POST"])
def editar(id_vinilo):
    if request.method == "POST":
        datos = request.form.to_dict()
        try:
            vinilo_service.editar(id_vinilo, datos)
        except ErrorValidacion as error:
            flash(str(error), "danger")
            return _formulario(datos, "Editar vinilo", 400)
        flash("Vinilo actualizado.", "success")
        return redirect(url_for("vinilos.lista"))
    return _formulario(vinilo_service.obtener(id_vinilo), "Editar vinilo")


@bp.post("/<int:id_vinilo>/eliminar")
def eliminar(id_vinilo):
    try:
        vinilo_service.eliminar(id_vinilo)
        flash("Vinilo eliminado.", "success")
    except ErrorValidacion as error:
        flash(str(error), "danger")
    return redirect(url_for("vinilos.lista"))
