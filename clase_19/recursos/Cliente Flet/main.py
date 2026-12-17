import flet as ft

from views.cliente_view import ClienteView
from views.producto_view import ProductoView
from views.venta_view import VentaView


def main(page: ft.Page):
    page.title = "Tienda - Cliente Flet"
    page.theme_mode = ft.ThemeMode.DARK
    contenido = ft.Column(expand=True)

    def cambiar_vista(e):
        vistas = {"ventas": VentaView, "clientes": ClienteView, "productos": ProductoView}
        contenido.controls = [vistas[e.control.value]()]
        page.update()

    page.add(
        ft.Dropdown(
            label="Seleccionar vista",
            value="ventas",
            options=[
                ft.dropdown.Option(key="ventas", text="Ventas"),
                ft.dropdown.Option(key="clientes", text="Clientes"),
                ft.dropdown.Option(key="productos", text="Productos"),
            ],
            on_select=cambiar_vista,
        ),
        contenido,
    )
    contenido.controls = [VentaView()]
    page.update()


if __name__ == "__main__":
    ft.run(main)
