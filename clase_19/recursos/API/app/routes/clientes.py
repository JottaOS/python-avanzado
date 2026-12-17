from flask import Blueprint, jsonify, request

from app.services import cliente_service

bp = Blueprint("clientes", __name__, url_prefix="/api/clientes")


@bp.get("")
def listar():
    return jsonify(cliente_service.listar(request.args.get("q", "")))


@bp.get("/<int:id_cliente>")
def obtener(id_cliente):
    return jsonify(cliente_service.obtener(id_cliente))


@bp.post("")
def crear():
    return jsonify(cliente_service.crear(request.get_json(silent=True) or {})), 201


@bp.put("/<int:id_cliente>")
def editar(id_cliente):
    return jsonify(cliente_service.editar(id_cliente, request.get_json(silent=True) or {}))


@bp.delete("/<int:id_cliente>")
def eliminar(id_cliente):
    cliente_service.eliminar(id_cliente)
    return "", 204
