import flet as ft
from database.seed import inicializar_db
from views.character_view import CharacterView
from views.move_view import MoveView


def main(page: ft.Page):
    page.title = "SF6 Manager"
    page.padding = 20
    page.window.width = 1200
    page.window.height = 800
    page.window.min_width = 900
    page.window.min_height = 600

    personajes_view = CharacterView()
    movimientos_view = MoveView()

    def cambiar_pestana(e):
        if e.control.selected_index == 0:
            personajes_view.refrescar()
        else:
            movimientos_view.refrescar()

    tabs = ft.Tabs(
        selected_index=0,
        length=2,
        expand=True,
        on_change=cambiar_pestana,
        content=ft.Column(
            controls=[
                ft.TabBar(
                    tabs=[
                        ft.Tab(label="Personajes", icon=ft.Icons.PERSON),
                        ft.Tab(
                            label="Movimientos",
                            icon=ft.Icons.SPORTS_MARTIAL_ARTS,
                        ),
                    ]
                ),
                ft.TabBarView(
                    controls=[personajes_view, movimientos_view],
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
                    "Street Fighter 6 - Gestión de personajes",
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
