from database.config import SessionLocal
from models.ticket import Ticket


class TicketDAO:
    def __init__(self):
        self.session = SessionLocal()

    def agregar(self, ticket: Ticket):
        self.session.add(ticket)
        self.session.commit()

    def obtener(self, ticket_id: int):
        return self.session.query(Ticket).filter(Ticket.id == ticket_id).first()

    def obtener_todos(self):
        return self.session.query(Ticket).all()

    def actualizar(self, ticket: Ticket):
        self.session.merge(ticket)
        self.session.commit()

    def eliminar(self, ticket: Ticket):
        self.session.delete(ticket)
        self.session.commit()
