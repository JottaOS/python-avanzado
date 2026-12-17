from datetime import date

from flask import Blueprint, jsonify, request

from app.services import venta_service

bp = Blueprint("ventas", __name__, url_prefix="/api/ventas")


@bp.get("")
def listar():
    fecha = request.args.get("fecha")
    return jsonify(
        venta_service.listar(
            request.args.get("documento", ""),
            date.fromisoformat(fecha) if fecha else None,
        )
    )


@bp.get("/<int:id_venta>")
def obtener(id_venta):
    return jsonify(venta_service.obtener(id_venta))


@bp.post("")
def crear():
    datos = request.get_json(silent=True) or {}
    venta = venta_service.crear(int(datos.get("id_cliente", 0)), datos.get("lineas", []))
    return jsonify(venta), 201
