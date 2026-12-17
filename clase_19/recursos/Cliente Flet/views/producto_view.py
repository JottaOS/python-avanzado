import flet as ft

import api
from views.cliente_view import gs, mostrar_error


class ProductoView(ft.Column):
    def __init__(self):
        super().__init__(expand=True)
        self.editando = None

        self.txt_codigo = ft.TextField(label="Código", col={"xs": 12, "md": 4})
        self.txt_descripcion = ft.TextField(label="Descripción", col={"xs": 12, "md": 8})
        self.txt_compra = ft.TextField(label="Precio de compra", col={"xs": 12, "md": 4},
                                       keyboard_type=ft.KeyboardType.NUMBER)
        self.txt_venta = ft.TextField(label="Precio de venta", col={"xs": 12, "md": 4},
                                      keyboard_type=ft.KeyboardType.NUMBER)
        self.txt_stock = ft.TextField(label="Stock", value="0", col={"xs": 12, "md": 4},
                                      keyboard_type=ft.KeyboardType.NUMBER)
        self.chk_estado = ft.Checkbox(label="Producto activo", value=True)
        self.txt_buscar = ft.TextField(label="Buscar por código o descripción", on_change=self.buscar)
        self.tabla = ft.DataTable(
            columns=[ft.DataColumn(ft.Text(t)) for t in
                     ("ID", "Código", "Descripción", "Compra", "Venta", "Stock", "Estado")],
            rows=[],
        )

        self.controls = [
            ft.Text("Gestión de productos", size=24, weight=ft.FontWeight.BOLD),
            ft.Container(
                ft.ResponsiveRow([
                    self.txt_codigo, self.txt_descripcion, self.txt_compra,
                    self.txt_venta, self.txt_stock, self.chk_estado,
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

    def did_mount(self):
        self.cargar_tabla()

    def cargar_tabla(self):
        try:
            productos = api.get("/productos", q=self.txt_buscar.value or "")
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.tabla.rows = [
            ft.DataRow(
                cells=[ft.DataCell(ft.Text(str(v))) for v in (
                    p["id_producto"], p["codigo"], p["descripcion"], gs(p["precio_compra"]),
                    gs(p["precio_venta"]), p["stock"], "Activo" if p["estado"] else "Inactivo")],
                on_select_change=lambda e, p=p: self.cargar_formulario(p),
            )
            for p in productos
        ]
        self.update()

    def cargar_formulario(self, p):
        self.editando = p
        self.txt_codigo.value = p["codigo"]
        self.txt_descripcion.value = p["descripcion"]
        self.txt_compra.value = str(p["precio_compra"])
        self.txt_venta.value = str(p["precio_venta"])
        self.txt_stock.value = str(p["stock"])
        self.chk_estado.value = p["estado"]
        self.update()

    def guardar(self, e):
        datos = {
            "codigo": self.txt_codigo.value or "",
            "descripcion": self.txt_descripcion.value or "",
            "precio_compra": self.txt_compra.value or "",
            "precio_venta": self.txt_venta.value or "",
            "stock": self.txt_stock.value or 0,
            "estado": self.chk_estado.value is True,
        }
        try:
            if self.editando:
                api.put(f"/productos/{self.editando['id_producto']}", datos)
            else:
                api.post("/productos", datos)
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.limpiar(None)
        self.cargar_tabla()

    def borrar(self, e):
        if not self.editando:
            mostrar_error(self.page, "Seleccione un producto para borrar.")
            return
        try:
            api.delete(f"/productos/{self.editando['id_producto']}")
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.limpiar(None)
        self.cargar_tabla()

    def limpiar(self, e):
        self.editando = None
        for campo in (self.txt_codigo, self.txt_descripcion, self.txt_compra, self.txt_venta):
            campo.value = ""
        self.txt_stock.value = "0"
        self.chk_estado.value = True
        self.update()

    def buscar(self, e):
        self.cargar_tabla()
