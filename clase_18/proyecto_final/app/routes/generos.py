from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from app.services.genero_service import GeneroService

bp = Blueprint("generos", __name__, url_prefix="/generos")
genero_service = GeneroService()


def _leer_formulario():
    return {"nombre": request.form.get("nombre", "")}


@bp.get("/")
def lista():
    q = request.args.get("q", "")
    return render_template("generos/lista.html", generos=genero_service.buscar(q), q=q)


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    genero = {}
    if request.method == "POST":
        genero = _leer_formulario()
        try:
            genero_service.crear_genero(genero)
            flash("Género creado.", "success")
            return redirect(url_for("generos.lista"))
        except ValueError as error:
            flash(str(error), "danger")
    return render_template("generos/form.html", genero=genero, titulo="Nuevo género")


@bp.route("/<int:id_genero>/editar", methods=["GET", "POST"])
def editar(id_genero):
    genero = genero_service.obtener(id_genero)
    if genero is None:
        abort(404)
    if request.method == "POST":
        genero = _leer_formulario()
        try:
            genero_service.editar_genero(id_genero, genero)
            flash("Género actualizado.", "success")
            return redirect(url_for("generos.lista"))
        except ValueError as error:
            flash(str(error), "danger")
    return render_template("generos/form.html", genero=genero, titulo="Editar género")


@bp.post("/<int:id_genero>/eliminar")
def eliminar(id_genero):
    try:
        genero_service.eliminar_genero(id_genero)
        flash("Género eliminado.", "success")
    except ValueError as error:
        flash(str(error), "danger")
    return redirect(url_for("generos.lista"))
