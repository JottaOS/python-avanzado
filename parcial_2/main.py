import flet as ft
from database.cargar_seed import inicializar_db
from views.llegada_view import LlegadaView
from views.salida_view import SalidaView
from views.viaje_view import ViajeView


def main(page: ft.Page):
    page.title = "Terminal de ómnibus"
    page.padding = 20
    page.window.width = 1200
    page.window.height = 800
    page.window.min_width = 900
    page.window.min_height = 600

    salida_view = SalidaView()
    llegada_view = LlegadaView()
    viaje_view = ViajeView()

    def cambiar_pestana(e):
        if e.control.selected_index == 0:
            salida_view.refrescar()
        if e.control.selected_index == 1:
            llegada_view.refrescar()
        else:
            viaje_view.refrescar()

    tabs = ft.Tabs(
        selected_index=0,
        length=3,
        expand=True,
        on_change=cambiar_pestana,
        content=ft.Column(
            controls=[
                ft.TabBar(
                    tabs=[
                        ft.Tab(label="Salidas", icon=ft.Icons.PERSON),
                        ft.Tab(label="Llegadas", icon=ft.Icons.PERSON),
                        ft.Tab(label="CRUD", icon=ft.Icons.PERSON),
                    ]
                ),
                ft.TabBarView(
                    controls=[salida_view, llegada_view, viaje_view],
                    expand=True,
                ),
            ],
            expand=True,
        ),
    )

    page.add(
        ft.Column(
            controls=[
                ft.Text(
                    "Terminal de ómnibus",
                    size=26,
                    weight=ft.FontWeight.BOLD,
                ),
                tabs,
            ],
            expand=True,
        )
    )


if __name__ == "__main__":
    inicializar_db()
    ft.run(main)
