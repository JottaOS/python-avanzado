from flask import jsonify, request, session
from services import laboratorio_service


def _exigir_admin():
    if session.get("rol") != "admin":
        raise PermissionError("solo un admin puede realizar esta operación")


def listar_laboratorios():
    return jsonify(laboratorio_service.listar())


def obtener_laboratorio(id: int):
    return jsonify(laboratorio_service.obtener(id))


def crear_laboratorio():
    _exigir_admin()
    return jsonify(laboratorio_service.crear(request.get_json(silent=True) or {})), 201


def editar_laboratorio(id: int):
    _exigir_admin()
    return jsonify(
        laboratorio_service.editar(id, request.get_json(silent=True) or {})
    ), 201


def eliminar_laboratorio(id: int):
    _exigir_admin()
    laboratorio_service.eliminar(id)

    return "", 201
