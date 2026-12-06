def validar_ticket(ticket):
    if not ticket.evento or not ticket.asistente:
        raise ValueError("evento y asistente son obligatorios")


def agregar_ticket(ticket_dao, ticket):
    validar_ticket(ticket)
    ticket_dao.agregar(ticket)


def obtener_ticket(ticket_dao, ticket_id):
    return ticket_dao.obtener(ticket_id)


def obtener_todos_tickets(ticket_dao):
    return ticket_dao.obtener_todos()


def actualizar_ticket(ticket_dao, ticket):
    validar_ticket(ticket)
    ticket_dao.actualizar(ticket)


def eliminar_ticket(ticket_dao, ticket):
    ticket_dao.eliminar(ticket)
