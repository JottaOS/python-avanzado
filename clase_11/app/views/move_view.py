import flet as ft
from models.move import MoveType
from services.move_service import MoveService
from sqlalchemy.exc import SQLAlchemyError


class MoveView(ft.Column):
    def __init__(self):
        super().__init__(expand=True)
        self.service = MoveService()

        self.dd_filtro_personaje = ft.Dropdown(
            label="Filtrar por personaje",
            value="todos",
            options=[ft.dropdown.Option(key="todos", text="Todos")],
            on_select=self.cambiar_filtro,
            width=300,
        )
        self.txt_buscar = ft.TextField(
            label="Buscar por movimiento o comando",
            on_change=self.buscar,
            expand=True,
        )

        self.dd_personaje = ft.Dropdown(
            label="Personaje",
            options=[],
            col={"xs": 12, "md": 6},
        )
        self.txt_nombre = ft.TextField(
            label="Nombre del movimiento", col={"xs": 12, "md": 6}
        )
        self.dd_tipo = ft.Dropdown(
            label="Tipo",
            options=[
                ft.dropdown.Option(key=tipo.value, text=tipo.value) for tipo in MoveType
            ],
            col={"xs": 12, "md": 6},
        )
        self.txt_comando = ft.TextField(label="Comando", col={"xs": 12, "md": 6})
        self.txt_dano = ft.TextField(
            label="Daño",
            keyboard_type=ft.KeyboardType.NUMBER,
            col={"xs": 12, "md": 6},
        )
        self.txt_startup = ft.TextField(
            label="Startup (frames)",
            keyboard_type=ft.KeyboardType.NUMBER,
            col={"xs": 12, "md": 6},
        )

        self.btn_guardar = ft.Button(
            "Guardar",
            on_click=self.guardar,
            bgcolor=ft.Colors.BLUE_600,
            color=ft.Colors.WHITE,
            icon=ft.Icons.SAVE,
        )
        self.btn_limpiar = ft.OutlinedButton(
            "Limpiar",
            on_click=self.limpiar,
            icon=ft.Icons.CLEAR,
        )
        self.btn_borrar = ft.Button(
            "Borrar",
            on_click=self.borrar,
            bgcolor=ft.Colors.RED_600,
            color=ft.Colors.WHITE,
            icon=ft.Icons.DELETE,
        )

        self.tabla = ft.DataTable(
            width=float("inf"),
            columns=[
                ft.DataColumn(label=ft.Text("ID")),
                ft.DataColumn(label=ft.Text("Personaje")),
                ft.DataColumn(label=ft.Text("Movimiento")),
                ft.DataColumn(label=ft.Text("Tipo")),
                ft.DataColumn(label=ft.Text("Comando")),
                ft.DataColumn(label=ft.Text("Daño")),
                ft.DataColumn(label=ft.Text("Startup")),
            ],
            rows=[],
        )

        self.id_editando = None
        self.nombre_editando = ""

        self.controls = [
            ft.Text("Gestión de movimientos", size=24, weight=ft.FontWeight.BOLD),
            ft.Row(
                controls=[self.dd_filtro_personaje, self.txt_buscar],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            ft.Container(
                content=ft.ResponsiveRow(
                    controls=[
                        self.dd_personaje,
                        self.txt_nombre,
                        self.dd_tipo,
                        self.txt_comando,
                        self.txt_dano,
                        self.txt_startup,
                        ft.Row(
                            controls=[
                                self.btn_guardar,
                                self.btn_limpiar,
                                self.btn_borrar,
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                    ]
                ),
                padding=10,
                bgcolor=ft.Colors.SURFACE_CONTAINER,
                border_radius=10,
            ),
            ft.Column(
                controls=[self.tabla],
                scroll=ft.ScrollMode.ADAPTIVE,
                expand=True,
            ),
        ]

    def mostrar_mensaje(self, mensaje: str, error: bool = False):
        self.page.show_dialog(
            ft.SnackBar(
                content=ft.Text(mensaje),
                bgcolor=ft.Colors.RED_400 if error else ft.Colors.GREEN_600,
                action="Cerrar",
            )
        )

    def did_mount(self):
        self.refrescar()

    def refrescar(self):
        self.cargar_personajes()
        self.cargar_tabla()

    def cargar_personajes(self):
        personajes = self.service.personajes()

        self.dd_personaje.options = [
            ft.dropdown.Option(key=str(personaje.id), text=personaje.name)
            for personaje in personajes
        ]
        self.dd_filtro_personaje.options = [
            ft.dropdown.Option(key="todos", text="Todos")
        ] + [
            ft.dropdown.Option(key=str(personaje.id), text=personaje.name)
            for personaje in personajes
        ]

        ids = {str(personaje.id) for personaje in personajes}
        if self.dd_personaje.value not in ids:
            self.dd_personaje.value = None
        if (
            self.dd_filtro_personaje.value != "todos"
            and self.dd_filtro_personaje.value not in ids
        ):
            self.dd_filtro_personaje.value = "todos"

        self.btn_guardar.disabled = not personajes

    def cargar_tabla(self):
        filtro_personaje = self.dd_filtro_personaje.value
        id_character = (
            int(filtro_personaje)
            if filtro_personaje and filtro_personaje != "todos"
            else None
        )
        filas = self.service.buscar(self.txt_buscar.value or "", id_character)
        self.tabla.rows = [
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(move.id))),
                    ft.DataCell(ft.Text(character.name)),
                    ft.DataCell(ft.Text(move.name)),
                    ft.DataCell(ft.Text(move.type.value)),
                    ft.DataCell(ft.Text(move.command)),
                    ft.DataCell(ft.Text(str(move.damage))),
                    ft.DataCell(ft.Text(str(move.startup_frames))),
                ],
                on_select_change=lambda e, seleccionado=move: self.cargar_formulario(
                    seleccionado
                ),
            )
            for move, character in filas
        ]
        self.update()

    def cargar_formulario(self, move):
        self.id_editando = move.id
        self.nombre_editando = move.name
        self.dd_personaje.value = str(move.id_character)
        self.txt_nombre.value = move.name
        self.dd_tipo.value = move.type.value
        self.txt_comando.value = move.command
        self.txt_dano.value = str(move.damage)
        self.txt_startup.value = str(move.startup_frames)
        self.update()

    def guardar(self, e):
        try:
            if not self.dd_personaje.value:
                raise ValueError("Seleccione un personaje.")
            id_character = int(self.dd_personaje.value)

            try:
                damage = int(self.txt_dano.value or "")
                startup_frames = int(self.txt_startup.value or "")
            except ValueError as ex:
                raise ValueError(
                    "El daño y el startup deben ser números enteros."
                ) from ex

            name = self.txt_nombre.value or ""
            move_type = MoveType(self.dd_tipo.value) if self.dd_tipo.value else None
            command = self.txt_comando.value or ""

            if self.id_editando:
                self.service.editar_movimiento(
                    self.id_editando,
                    id_character,
                    name,
                    move_type,
                    command,
                    damage,
                    startup_frames,
                )
            else:
                self.service.crear_movimiento(
                    id_character,
                    name,
                    move_type,
                    command,
                    damage,
                    startup_frames,
                )

            self.limpiar(None)
            self.refrescar()
            self.mostrar_mensaje("Movimiento guardado correctamente.")
        except (ValueError, SQLAlchemyError) as ex:
            self.mostrar_mensaje(str(ex), error=True)

    def borrar(self, e):
        if not self.id_editando:
            self.mostrar_mensaje("Seleccione un movimiento para borrar.", error=True)
            return
        self.page.show_dialog(
            ft.AlertDialog(
                modal=True,
                title=ft.Text("Eliminar movimiento"),
                content=ft.Text(f"¿Está seguro de eliminar {self.nombre_editando}?"),
                actions=[
                    ft.TextButton("Cancelar", on_click=self.cerrar_dialogo),
                    ft.Button(
                        "Eliminar",
                        on_click=self.confirmar_borrado,
                        bgcolor=ft.Colors.RED_600,
                        color=ft.Colors.WHITE,
                    ),
                ],
            )
        )

    def confirmar_borrado(self, e):
        self.page.pop_dialog()
        try:
            self.service.eliminar_movimiento(self.id_editando)
            self.limpiar(None)
            self.refrescar()
            self.mostrar_mensaje("Movimiento eliminado correctamente.")
        except (ValueError, SQLAlchemyError) as ex:
            self.mostrar_mensaje(str(ex), error=True)

    def cerrar_dialogo(self, e):
        self.page.pop_dialog()

    def limpiar(self, e):
        self.id_editando = None
        self.nombre_editando = ""
        self.dd_personaje.value = None
        self.txt_nombre.value = ""
        self.dd_tipo.value = None
        self.txt_comando.value = ""
        self.txt_dano.value = ""
        self.txt_startup.value = ""
        self.update()

    def cambiar_filtro(self, e):
        self.cargar_tabla()

    def buscar(self, e):
        self.cargar_tabla()
