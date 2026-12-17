import flet as ft

import api


def mostrar_error(page: ft.Page, mensaje: str):
    page.show_dialog(ft.SnackBar(ft.Text(mensaje), bgcolor=ft.Colors.RED_400))


def gs(valor) -> str:
    return f"{int(valor):,}".replace(",", ".")


class ClienteView(ft.Column):
    def __init__(self):
        super().__init__(expand=True)
        self.editando = None  # cliente seleccionado en la tabla (None = nuevo)

        self.txt_nombre = ft.TextField(label="Nombre completo", col={"xs": 12, "md": 6})
        self.txt_documento = ft.TextField(label="Documento", col={"xs": 12, "md": 6})
        self.txt_email = ft.TextField(label="Correo electrónico", col={"xs": 12, "md": 6})
        self.txt_telefono = ft.TextField(label="Teléfono", col={"xs": 12, "md": 6})
        self.txt_direccion = ft.TextField(label="Dirección", col={"xs": 12, "md": 6})
        self.chk_estado = ft.Checkbox(label="Cliente activo", value=True, col={"xs": 12, "md": 6})
        self.txt_buscar = ft.TextField(label="Buscar por nombre o documento", on_change=self.buscar)
        self.tabla = ft.DataTable(
            columns=[ft.DataColumn(ft.Text(t)) for t in
                     ("ID", "Nombre", "Documento", "Correo", "Teléfono", "Estado")],
            rows=[],
        )

        self.controls = [
            ft.Text("Gestión de clientes", size=24, weight=ft.FontWeight.BOLD),
            ft.Container(
                ft.ResponsiveRow([
                    self.txt_nombre, self.txt_documento, self.txt_email,
                    self.txt_telefono, self.txt_direccion, self.chk_estado,
                    ft.Row([
                        ft.Button("Guardar", icon=ft.Icons.SAVE, on_click=self.guardar),
                        ft.OutlinedButton("Limpiar", icon=ft.Icons.CLEAR, on_click=self.limpiar),
                        ft.Button("Borrar", icon=ft.Icons.DELETE, on_click=self.borrar,
                                  bgcolor=ft.Colors.RED_600, color=ft.Colors.WHITE),
                    ], alignment=ft.MainAxisAlignment.CENTER),
                ]),
                padding=10, bgcolor=ft.Colors.SURFACE_CONTAINER, border_radius=10,
            ),
            self.txt_buscar,
            ft.Column([self.tabla], scroll=ft.ScrollMode.ADAPTIVE, expand=True),
        ]

    # Se ejecuta cuando la vista ya está en la página
    def did_mount(self):
        self.cargar_tabla()

    def cargar_tabla(self):
        try:
            clientes = api.get("/clientes", q=self.txt_buscar.value or "")
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.tabla.rows = [
            ft.DataRow(
                cells=[ft.DataCell(ft.Text(str(v))) for v in (
                    c["id_cliente"], c["nombre_completo"], c["documento"], c["email"],
                    c["telefono"], "Activo" if c["estado"] else "Inactivo")],
                on_select_change=lambda e, c=c: self.cargar_formulario(c),
            )
            for c in clientes
        ]
        self.update()

    def cargar_formulario(self, c):
        self.editando = c
        self.txt_nombre.value = c["nombre_completo"]
        self.txt_documento.value = c["documento"]
        self.txt_email.value = c["email"]
        self.txt_telefono.value = c["telefono"]
        self.txt_direccion.value = c["direccion"]
        self.chk_estado.value = c["estado"]
        self.update()

    def guardar(self, e):
        datos = {
            "nombre_completo": self.txt_nombre.value or "",
            "documento": self.txt_documento.value or "",
            "email": self.txt_email.value or "",
            "telefono": self.txt_telefono.value or "",
            "direccion": self.txt_direccion.value or "",
            "estado": self.chk_estado.value is True,
        }
        try:
            if self.editando:
                api.put(f"/clientes/{self.editando['id_cliente']}", datos)
            else:
                api.post("/clientes", datos)
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.limpiar(None)
        self.cargar_tabla()

    def borrar(self, e):
        if not self.editando:
            mostrar_error(self.page, "Seleccione un cliente para borrar.")
            return
        try:
            api.delete(f"/clientes/{self.editando['id_cliente']}")
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.limpiar(None)
        self.cargar_tabla()

    def limpiar(self, e):
        self.editando = None
        for campo in (self.txt_nombre, self.txt_documento, self.txt_email,
                      self.txt_telefono, self.txt_direccion):
            campo.value = ""
        self.chk_estado.value = True
        self.update()

    def buscar(self, e):
        self.cargar_tabla()
