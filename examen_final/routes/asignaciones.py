from datetime import date

from flask import abort, flash, redirect, render_template, request, session, url_for
from services import asignacion_service


def lista_asignaciones():
    fecha = date.fromisoformat(request.args.get("fecha", ""))

    return render_template(
        "lista_asignaciones.html",
        fecha_seleccionada=fecha,
        asignaciones=asignacion_service.listar_por_fecha(fecha),
    )


def nueva_asignacion():
    if request.method == "POST":
        try:
            asignacion = asignacion_service.crear(request.form, session["usuario_id"])
            flash("Asignación registrada", "success")
            return redirect(url_for("detalle_asignacion", id=asignacion["id"]))
        except ValueError as error:
            flash(str(error), "danger")

        laboratorios, tipos_actividad = asignacion_service.obtener_opciones()

        return render_template(
            "nueva_asignacion.html",
            laboratorios=laboratorios,
            tipos_actividad=tipos_actividad,
        )


def detalle_asignacion(id):
    asignacion = asignacion_service.obtener(id)

    if asignacion is None:
        abort(404)

    return render_template("detalle_asignacion.html", asignacion=asignacion)


def cancelar_asignacion(id):
    try:
        asignacion_service.cancelar(id, session["usuario_id"], session["rol"])
        flash("asignación cancelada", "success")
    except (LookupError, PermissionError) as error:
        flash(str(error), "danger")

    return redirect(url_for("lista_asignaciones"))
