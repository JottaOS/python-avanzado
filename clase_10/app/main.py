import flet as ft
from database.config import Base, engine
from views.cliente_view import ClienteView


def main(page: ft.Page):
    page.title = "Gestión de Clientes - MVC + Flet"
    page.add(ClienteView())


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    ft.run(main)
