from datetime import date

import flet as ft
from services.cliente_service import ClienteService


class ClienteView(ft.Column):
    def __init__(self):
        super().__init__(expand=True)
        self.service = ClienteService()

        # --- Campos del formulario ---
        self.txt_nombre_completo = ft.TextField(
            label="Nombre completo", col={"xs": 12, "md": 6}
        )
        self.txt_documento = ft.TextField(label="Documento", col={"xs": 12, "md": 6})
        self.txt_email = ft.TextField(label="Email", col={"xs": 12, "md": 6})
        self.txt_telefono = ft.TextField(label="Teléfono", col={"xs": 12, "md": 6})
        self.txt_direccion = ft.TextField(label="Dirección", col={"xs": 12, "md": 6})

        # --- DatePicker ---
        self.txt_fecha = ft.TextField(
            label="Fecha registro", read_only=True, col={"xs": 12, "md": 6}
        )
        self.date_picker = ft.DatePicker(on_change=self.on_date_selected)
        self.txt_fecha.on_click = self.abrir_date_picker

        # --- Botones ---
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

        # --- Búsqueda + tabla ---
        self.txt_buscar = ft.TextField(
            label="Buscar", on_change=self.buscar, width=float("inf")
        )

        self.tabla = ft.DataTable(
            width=float("inf"),
            columns=[
                ft.DataColumn(label=ft.Text("Nombre completo")),
                ft.DataColumn(label=ft.Text("Documento")),
                ft.DataColumn(label=ft.Text("Email")),
                ft.DataColumn(label=ft.Text("Teléfono")),
                ft.DataColumn(label=ft.Text("Dirección")),
                ft.DataColumn(label=ft.Text("Fecha")),
            ],
            rows=[],
        )

        self.cliente_editando = None
        self.controls = [
            ft.Container(
                content=ft.ResponsiveRow(
                    controls=[
                        self.txt_nombre_completo,
                        self.txt_documento,
                        self.txt_email,
                        self.txt_telefono,
                        self.txt_direccion,
                        self.txt_fecha,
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

    # ============================================================
    # SnackBar para errores
    # ============================================================
    def mostrar_error(self, mensaje: str):
        self.page.show_dialog(
            ft.SnackBar(
                content=ft.Text(mensaje),
                bgcolor=ft.Colors.RED_400,
                action="Cerrar",
            )
        )

    # ============================================================
    # DatePicker
    # ============================================================
    def abrir_date_picker(self, e):
        self.page.show_dialog(self.date_picker)

    def on_date_selected(self, e):
        self.txt_fecha.value = str(self.date_picker.value)
        self.update()

    def did_mount(self):
        self.cargar_tabla(self.service.buscar(""))

    # ============================================================
    # Cargar tabla
    # ============================================================
    def cargar_tabla(self, clientes):
        self.tabla.rows = []
        for c in clientes:
            self.tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(c.nombre_completo)),
                        ft.DataCell(ft.Text(c.documento)),
                        ft.DataCell(ft.Text(c.email)),
                        ft.DataCell(ft.Text(c.telefono)),
                        ft.DataCell(ft.Text(c.direccion)),
                        ft.DataCell(ft.Text(str(c.fecha_registro))),
                    ],
                    on_select_change=lambda e, cli=c: self.cargar_formulario(cli),
                )
            )
        self.update()

    # ============================================================
    # Cargar formulario para editar
    # ============================================================
    def cargar_formulario(self, cliente):
        self.cliente_editando = cliente
        self.txt_nombre_completo.value = cliente.nombre_completo
        self.txt_documento.value = cliente.documento
        self.txt_email.value = cliente.email
        self.txt_telefono.value = cliente.telefono
        self.txt_direccion.value = cliente.direccion
        self.txt_fecha.value = str(cliente.fecha_registro)
        self.update()

    # ============================================================
    # Guardar (crear o editar)
    # ============================================================
    def guardar(self, e):
        try:
            nombre_completo = self.txt_nombre_completo.value
            documento = self.txt_documento.value
            email = self.txt_email.value
            telefono = self.txt_telefono.value
            direccion = self.txt_direccion.value
            fecha = date.fromisoformat(self.txt_fecha.value.split(" ")[0])

            if self.cliente_editando:
                self.service.editar_cliente(
                    self.cliente_editando.id_cliente,
                    nombre_completo,
                    documento,
                    email,
                    telefono,
                    direccion,
                    fecha,
                )
            else:
                self.service.crear_cliente(
                    nombre_completo, documento, email, telefono, direccion, fecha
                )

            self.limpiar(None)
            self.cargar_tabla(self.service.buscar(""))

        except Exception as ex:  # noqa: BLE001
            self.mostrar_error(str(ex))

    # ============================================================
    # Borrar
    # ============================================================

    def borrar(self, e):
        if not self.cliente_editando:
            self.mostrar_error("Seleccione un cliente para borrar.")
            return
        try:
            self.service.eliminar_cliente(self.cliente_editando.id_cliente)
            self.limpiar(None)
            self.cargar_tabla(self.service.buscar(""))
        except Exception as ex:  # noqa: BLE001
            self.mostrar_error(str(ex))

    # ============================================================
    # Limpiar formulario
    # ============================================================
    def limpiar(self, e):
        self.cliente_editando = None
        self.txt_nombre_completo.value = ""
        self.txt_documento.value = ""
        self.txt_email.value = ""
        self.txt_telefono.value = ""
        self.txt_direccion.value = ""
        self.txt_fecha.value = ""
        self.update()

    # ============================================================
    # Buscar
    # ============================================================
    def buscar(self, e):
        texto = self.txt_buscar.value
        clientes = self.service.buscar(texto)
        self.cargar_tabla(clientes)
