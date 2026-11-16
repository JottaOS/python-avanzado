import flet as ft
from models.character import CharacterType, Difficulty
from services.character_service import CharacterService
from sqlalchemy.exc import SQLAlchemyError


class CharacterView(ft.Column):
    def __init__(self):
        super().__init__(expand=True)
        self.service = CharacterService()

        self.txt_nombre = ft.TextField(label="Nombre", col={"xs": 12, "md": 6})
        self.dd_tipo = ft.Dropdown(
            label="Tipo",
            options=[
                ft.dropdown.Option(key=tipo.value, text=tipo.value)
                for tipo in CharacterType
            ],
            col={"xs": 12, "md": 6},
        )
        self.txt_salud = ft.TextField(
            label="Salud",
            keyboard_type=ft.KeyboardType.NUMBER,
            col={"xs": 12, "md": 6},
        )
        self.dd_dificultad = ft.Dropdown(
            label="Dificultad",
            options=[
                ft.dropdown.Option(key=dificultad.value, text=dificultad.value)
                for dificultad in Difficulty
            ],
            col={"xs": 12, "md": 6},
        )
        self.txt_combo = ft.TextField(
            label="Daño máximo del combo",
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

        self.txt_buscar = ft.TextField(
            label="Buscar personaje por nombre",
            on_change=self.buscar,
            width=float("inf"),
        )
        self.tabla = ft.DataTable(
            width=float("inf"),
            columns=[
                ft.DataColumn(label=ft.Text("ID")),
                ft.DataColumn(label=ft.Text("Nombre")),
                ft.DataColumn(label=ft.Text("Tipo")),
                ft.DataColumn(label=ft.Text("Salud")),
                ft.DataColumn(label=ft.Text("Dificultad")),
                ft.DataColumn(label=ft.Text("Combo máximo")),
            ],
            rows=[],
        )

        self.id_editando = None
        self.nombre_editando = ""

        self.controls = [
            ft.Text("Gestión de personajes", size=24, weight=ft.FontWeight.BOLD),
            ft.Container(
                content=ft.ResponsiveRow(
                    controls=[
                        self.txt_nombre,
                        self.dd_tipo,
                        self.txt_salud,
                        self.dd_dificultad,
                        self.txt_combo,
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
            self.txt_buscar,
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
        self.cargar_tabla(self.service.buscar(self.txt_buscar.value or ""))

    def cargar_tabla(self, personajes):
        self.tabla.rows = [
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(personaje.id))),
                    ft.DataCell(ft.Text(personaje.name)),
                    ft.DataCell(ft.Text(personaje.type.value)),
                    ft.DataCell(ft.Text(str(personaje.health))),
                    ft.DataCell(ft.Text(personaje.difficulty.value)),
                    ft.DataCell(ft.Text(str(personaje.max_damage_combo))),
                ],
                on_select_change=lambda e, seleccionado=personaje: (
                    self.cargar_formulario(seleccionado)
                ),
            )
            for personaje in personajes
        ]
        self.update()

    def cargar_formulario(self, personaje):
        self.id_editando = personaje.id
        self.nombre_editando = personaje.name
        self.txt_nombre.value = personaje.name
        self.dd_tipo.value = personaje.type.value
        self.txt_salud.value = str(personaje.health)
        self.dd_dificultad.value = personaje.difficulty.value
        self.txt_combo.value = str(personaje.max_damage_combo)
        self.update()

    def guardar(self, e):
        try:
            try:
                health = int(self.txt_salud.value or "")
                max_damage_combo = int(self.txt_combo.value or "")
            except ValueError as ex:
                raise ValueError(
                    "La salud y el combo máximo deben ser números enteros."
                ) from ex

            name = self.txt_nombre.value or ""
            character_type = (
                CharacterType(self.dd_tipo.value) if self.dd_tipo.value else None
            )
            difficulty = (
                Difficulty(self.dd_dificultad.value)
                if self.dd_dificultad.value
                else None
            )

            if self.id_editando:
                self.service.editar_personaje(
                    self.id_editando,
                    name,
                    character_type,
                    health,
                    difficulty,
                    max_damage_combo,
                )
            else:
                self.service.crear_personaje(
                    name,
                    character_type,
                    health,
                    difficulty,
                    max_damage_combo,
                )

            self.limpiar(None)
            self.refrescar()
            self.mostrar_mensaje("Personaje guardado correctamente.")
        except (ValueError, SQLAlchemyError) as ex:
            self.mostrar_mensaje(str(ex), error=True)

    def borrar(self, e):
        if not self.id_editando:
            self.mostrar_mensaje("Seleccione un personaje para borrar.", error=True)
            return
        self.page.show_dialog(
            ft.AlertDialog(
                modal=True,
                title=ft.Text("Eliminar personaje"),
                content=ft.Text(f"¿Está seguro de eliminar a {self.nombre_editando}?"),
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
            self.service.eliminar_personaje(self.id_editando)
            self.limpiar(None)
            self.refrescar()
            self.mostrar_mensaje("Personaje eliminado correctamente.")
        except (ValueError, SQLAlchemyError) as ex:
            self.mostrar_mensaje(str(ex), error=True)

    def cerrar_dialogo(self, e):
        self.page.pop_dialog()

    def limpiar(self, e):
        self.id_editando = None
        self.nombre_editando = ""
        self.txt_nombre.value = ""
        self.dd_tipo.value = None
        self.txt_salud.value = ""
        self.dd_dificultad.value = None
        self.txt_combo.value = ""
        self.update()

    def buscar(self, e):
        self.refrescar()
