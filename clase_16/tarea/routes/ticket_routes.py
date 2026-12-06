from datetime import date

from DAOs.ticket_dao import TicketDAO
from flask import Blueprint, jsonify, request
from models.ticket import Ticket
from services import ticket_service as service

ticket_dao = TicketDAO()
ticket_routes = Blueprint("ticket_routes", __name__)


@ticket_routes.route("/tickets", methods=["GET"])
def obtener_tickets():
    return jsonify([t.to_dict() for t in service.obtener_todos_tickets(ticket_dao)])


@ticket_routes.route("/tickets/<int:id>", methods=["GET"])
def obtener_ticket(id):
    ticket = service.obtener_ticket(ticket_dao, id)
    if ticket:
        return jsonify(ticket.to_dict())
    return ("Ticket no encontrado", 404)


@ticket_routes.route("/tickets", methods=["POST"])
def crear_ticket():
    datos = request.get_json(silent=True) or {}
    try:
        nuevo = Ticket(
            evento=datos.get("evento"),
            asistente=datos.get("asistente"),
            fecha_evento=date.fromisoformat(datos.get("fecha_evento", "")),
        )
        service.agregar_ticket(ticket_dao, nuevo)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    return jsonify(nuevo.to_dict()), 201


@ticket_routes.route("/tickets/<int:id>", methods=["PATCH"])
def editar_ticket(id):
    datos = request.get_json(silent=True) or {}
    ticket = service.obtener_ticket(ticket_dao, id)
    if not ticket:
        return ("Ticket no encontrado", 404)
    try:
        ticket.evento = datos.get("evento", ticket.evento)
        ticket.asistente = datos.get("asistente", ticket.asistente)
        if "fecha_evento" in datos:
            ticket.fecha_evento = date.fromisoformat(datos["fecha_evento"])
        service.actualizar_ticket(ticket_dao, ticket)
    except ValueError as e:
        # descarta los cambios a medio aplicar para que no queden en la sesión
        ticket_dao.session.rollback()
        return jsonify({"error": str(e)}), 400
    return jsonify(ticket.to_dict())


@ticket_routes.route("/tickets/<int:id>", methods=["DELETE"])
def borrar_ticket(id):
    ticket = service.obtener_ticket(ticket_dao, id)
    if ticket:
        service.eliminar_ticket(ticket_dao, ticket)
        return ("Ticket eliminado", 204)
    return ("Ticket no encontrado", 404)
