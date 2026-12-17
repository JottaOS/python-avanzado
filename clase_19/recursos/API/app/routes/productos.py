from flask import Blueprint, jsonify, request

from app.services import producto_service

bp = Blueprint("productos", __name__, url_prefix="/api/productos")


@bp.get("")
def listar():
    return jsonify(producto_service.listar(request.args.get("q", "")))


@bp.get("/<int:id_producto>")
def obtener(id_producto):
    return jsonify(producto_service.obtener(id_producto))


@bp.post("")
def crear():
    return jsonify(producto_service.crear(request.get_json(silent=True) or {})), 201


@bp.put("/<int:id_producto>")
def editar(id_producto):
    return jsonify(producto_service.editar(id_producto, request.get_json(silent=True) or {}))


@bp.delete("/<int:id_producto>")
def eliminar(id_producto):
    producto_service.eliminar(id_producto)
    return "", 204
