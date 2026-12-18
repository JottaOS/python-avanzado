from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from app.services.artista_service import ArtistaService

bp = Blueprint("artistas", __name__, url_prefix="/artistas")
artista_service = ArtistaService()


def _leer_formulario():
    return {campo: request.form.get(campo, "") for campo in ("nombre", "pais")}


@bp.get("/")
def lista():
    q = request.args.get("q", "")
    return render_template(
        "artistas/lista.html", artistas=artista_service.buscar(q), q=q
    )


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    artista = {}
    if request.method == "POST":
        artista = _leer_formulario()
        try:
            artista_service.crear_artista(artista)
            flash("Artista creado.", "success")
            return redirect(url_for("artistas.lista"))
        except ValueError as error:
            flash(str(error), "danger")
    return render_template(
        "artistas/form.html", artista=artista, titulo="Nuevo artista"
    )


@bp.route("/<int:id_artista>/editar", methods=["GET", "POST"])
def editar(id_artista):
    artista = artista_service.obtener(id_artista)
    if artista is None:
        abort(404)
    if request.method == "POST":
        artista = _leer_formulario()
        try:
            artista_service.editar_artista(id_artista, artista)
            flash("Artista actualizado.", "success")
            return redirect(url_for("artistas.lista"))
        except ValueError as error:
            flash(str(error), "danger")
    return render_template(
        "artistas/form.html", artista=artista, titulo="Editar artista"
    )


@bp.post("/<int:id_artista>/eliminar")
def eliminar(id_artista):
    try:
        artista_service.eliminar_artista(id_artista)
        flash("Artista eliminado.", "success")
    except ValueError as error:
        flash(str(error), "danger")
    return redirect(url_for("artistas.lista"))
