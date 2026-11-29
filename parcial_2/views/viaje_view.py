from datetime import date, datetime, time

import flet as ft
from services.viaje_service import ViajeService
from sqlalchemy.exc import SQLAlchemyError

"""
Pestaña 3: Administración de Viajes - CRUD (16 pts):
Selector superior para alternar entre Llegada y Salida.
Formulario de alta y edición con validación:
Selección de Empresa y Destino mediante Combobox (ft.Dropdown) poblados desde la base de datos.
Selector de Fecha y Hora (ft.DatePicker / ft.TimePicker o controles equivalentes).
Campos de texto para Número de Viaje y Andén.
Componente de búsqueda por número de viaje y lista interactiva para seleccionar un registro existente, 
cargarlo en el formulario para su edición o proceder a su eliminación.
"""


class ViajeView(ft.Column):
    def __init__(self):
        super().__init__(expand=True)
        self.service = ViajeService()

        # inputs de formulario
        self.dd_tipo = ft.Dropdown(
            label="Tipo de viaje",
            value="SALIDA",
            options=[
                ft.dropdown.Option(key="SALIDA", text="Salida"),
                ft.dropdown.Option(key="LLEGADA", text="Llegada"),
            ],
            on_select=self.cambiar_tipo,
            width=200,
        )

        self.dd_empresa = ft.Dropdown(
            label="Empresa",
            options=[],
            col={"xs": 12, "md": 6},
        )

        self.dd_destino = ft.Dropdown(
            label="Destino",
            options=[],
            col={"xs": 12, "md": 6},
        )

        # separar date picker y txt de fecha
        self.txt_fecha = ft.TextField(
            label="Fecha", read_only=True, col={"xs": 12, "md": 3}
        )
        self.date_picker = ft.DatePicker(on_change=self.on_date_selected)
        self.txt_fecha.on_click = self.abrir_date_picker

        self.txt_hora = ft.TextField(
            label="Hora", read_only=True, col={"xs": 12, "md": 3}
        )
        self.txt_hora.on_click = self.abrir_time_picker
        self.time_picker = ft.TimePicker(on_change=self.on_time_selected)

        self.txt_numero = ft.TextField(label="Numero de viaje", col={"xs": 12, "md": 3})
        self.txt_anden = ft.TextField(label="Anden", col={"xs": 12, "md": 3})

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
            label="Buscar viaje por número",
            on_change=self.buscar,
            width=float("inf"),
        )

        self.btn_refrescar = ft.IconButton(
            icon=ft.Icons.REFRESH, on_click=self.refrescar_click
        )

        self.tabla = ft.DataTable(
            width=float("inf"),
            columns=[
                ft.DataColumn(label=ft.Text("Número")),
                ft.DataColumn(label=ft.Text("Fecha y hora")),
                ft.DataColumn(label=ft.Text("Destino / Origen")),
                ft.DataColumn(label=ft.Text("Empresa")),
                ft.DataColumn(label=ft.Text("Anden")),
            ],
            rows=[],
        )

        self.id_editando = None
        self.numero_editando = ""

        self.controls = [
            ft.Container(
                content=ft.ResponsiveRow(
                    controls=[
                        self.dd_empresa,
                        self.dd_destino,
                        self.txt_fecha,
                        self.txt_hora,
                        self.txt_numero,
                        self.txt_anden,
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

    def abrir_date_picker(self, e):
        self.page.show_dialog(self.date_picker)

    def on_date_selected(self, e):
        if self.date_picker.value:
            self.txt_fecha.value = date.strftime(self.date_picker.value, "%Y-%m-%d")
            self.update()

    def abrir_time_picker(self, e):
        self.page.show_dialog(self.time_picker)

    def on_time_selected(self, e):
        if self.time_picker.value:
            self.txt_hora.value = time.strftime(self.time_picker.value, "%H:%M")
            self.update()

    def did_mount(self):
        self.cargar_tabla()

    def refrescar(self):
        self.cargar_combos()
        self.cargar_tabla()

    def cargar_combos(self):
        self.dd_empresa.options = [
            ft.dropdown.Option(key=str(empresa.id), text=empresa.nombre)
            for empresa in self.service.empresas()
        ]
        self.dd_destino.options = [
            ft.dropdown.Option(key=str(destino.id), text=destino.ciudad)
            for destino in self.service.destinos()
        ]

    def cargar_tabla(self):
        filas = self.service.buscar(self.txt_buscar.value or "", self.dd_tipo.value)
        self.tabla.rows = [
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(viaje.numero_viaje)),
                    ft.DataCell(ft.Text(viaje.fecha_hora.strftime("%Y-%m-%d %H:%M"))),
                    ft.DataCell(ft.Text(destino.ciudad)),
                    ft.DataCell(ft.Text(empresa.nombre)),
                    ft.DataCell(ft.Text(viaje.anden)),
                ],
                on_select_change=lambda e, seleccionado=viaje: self.cargar_formulario(
                    seleccionado
                ),
            )
            for viaje, empresa, destino in filas
        ]
        self.update()

    def cargar_formulario(self, viaje):
        self.id_editando = viaje.id
        self.numero_editando = viaje.numero_viaje
        self.dd_empresa.value = str(viaje.empresa_id)
        self.dd_destino.value = str(viaje.destino_id)
        self.txt_fecha.value = viaje.fecha_hora.strftime("%Y-%m-%d")
        self.txt_hora.value = viaje.fecha_hora.strftime("%H:%M")
        self.txt_numero.value = viaje.numero_viaje
        self.txt_anden.value = viaje.anden

        self.update()

    def limpiar(self, e):
        self.id_editando = None
        self.numero_editando = ""
        self.dd_empresa.value = None
        self.dd_destino.value = None
        self.txt_fecha.value = ""
        self.txt_hora.value = ""
        self.txt_numero.value = ""
        self.txt_anden = ""
        self.update()

    def cambiar_tipo(self, e):
        self.limpiar(None)
        self.cargar_tabla()

    def guardar(self, e):
        try:
            if not self.dd_empresa.value:
                raise ValueError("Seleccione una empresa")

            if not self.dd_destino.value:
                raise ValueError("Selecccione un destino")

            empresa_id = int(self.dd_empresa.value)
            destino_id = int(self.dd_destino.value)

            try:
                fecha_hora = datetime.combine(
                    date.fromisoformat(self.txt_fecha.value or ""),
                    time.fromisoformat(self.txt_hora.value or ""),
                )
            except ValueError as ex:
                raise ValueError("Seleccione la fecha y hora") from ex

            numero_viaje = self.txt_numero.value or ""
            tipo = self.dd_tipo.value
            anden = self.txt_anden.value or ""

            if self.id_editando:
                self.service.editar_viaje(
                    self.id_editando,
                    numero_viaje,
                    tipo,
                    fecha_hora,
                    anden,
                    empresa_id,
                    destino_id,
                )
            else:
                self.service.crear_viaje(
                    numero_viaje, tipo, fecha_hora, anden, empresa_id, destino_id
                )

            self.limpiar(None)
            self.refrescar()
            self.mostrar_mensaje("Viaje guardado correctamente")
        except (ValueError, SQLAlchemyError) as ex:
            self.mostrar_mensaje(str(ex), error=True)

    def borrar(self, e):
        if not self.id_editando:
            self.mostrar_mensaje("Seleccione un viaje para borrar.", error=True)
            return
        try:
            self.service.eliminar_viaje(self.id_editando)
            self.limpiar(None)
            self.refrescar()
            self.mostrar_mensaje("Viaje borrado exitosamente")
        except Exception as ex:  # noqa: BLE001
            self.mostrar_mensaje(str(ex), error=True)

    def refrescar_click(self, e):
        self.refrescar()

    def buscar(self, e):
        self.cargar_tabla()
