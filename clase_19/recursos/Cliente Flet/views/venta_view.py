import flet as ft

import api
from views.cliente_view import gs, mostrar_error


class VentaView(ft.Column):
    def __init__(self):
        super().__init__(expand=True)
        self.carrito = []  # [{"id_producto", "descripcion", "cantidad", "precio"}]
        self.productos = {}

        # --- Formulario de nueva venta ---
        self.dd_cliente = ft.Dropdown(label="Cliente", col={"xs": 12, "md": 6})
        self.dd_producto = ft.Dropdown(label="Producto", col={"xs": 12, "md": 4})
        self.txt_cantidad = ft.TextField(label="Cantidad", value="1", col={"xs": 6, "md": 2},
                                         keyboard_type=ft.KeyboardType.NUMBER)
        self.tabla_carrito = ft.DataTable(
            columns=[ft.DataColumn(ft.Text(t)) for t in
                     ("Producto", "Cantidad", "Precio", "Subtotal", "")],
            rows=[],
        )
        self.lbl_total = ft.Text("Total (sin IVA): 0", weight=ft.FontWeight.BOLD)

        # --- Listado ---
        self.txt_documento = ft.TextField(label="Filtrar por documento", on_change=self.cargar_tabla)
        self.tabla = ft.DataTable(
            columns=[ft.DataColumn(ft.Text(t)) for t in
                     ("N°", "Fecha", "Cliente", "Documento", "Total")],
            rows=[],
        )

        self.controls = [
            ft.Text("Gestión de ventas", size=24, weight=ft.FontWeight.BOLD),
            ft.Container(
                ft.Column([
                    ft.ResponsiveRow([self.dd_cliente, self.dd_producto, self.txt_cantidad]),
                    ft.Row([
                        ft.OutlinedButton("Agregar producto", icon=ft.Icons.ADD, on_click=self.agregar),
                        self.lbl_total,
                    ]),
                    self.tabla_carrito,
                    ft.Row([
                        ft.Button("Registrar venta", icon=ft.Icons.SAVE, on_click=self.registrar),
                        ft.OutlinedButton("Limpiar", icon=ft.Icons.CLEAR, on_click=self.limpiar),
                    ], alignment=ft.MainAxisAlignment.CENTER),
                ]),
                padding=10, bgcolor=ft.Colors.SURFACE_CONTAINER, border_radius=10,
            ),
            self.txt_documento,
            ft.Column([self.tabla], scroll=ft.ScrollMode.ADAPTIVE, expand=True),
        ]

    def did_mount(self):
        self.cargar_opciones()
        self.cargar_tabla()

    def cargar_opciones(self):
        try:
            clientes = [c for c in api.get("/clientes") if c["estado"]]
            productos = [p for p in api.get("/productos") if p["estado"] and p["stock"] > 0]
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.productos = {str(p["id_producto"]): p for p in productos}
        self.dd_cliente.options = [
            ft.dropdown.Option(key=str(c["id_cliente"]), text=f"{c['nombre_completo']} ({c['documento']})")
            for c in clientes
        ]
        self.dd_producto.options = [
            ft.dropdown.Option(key=k, text=f"{p['descripcion']} (stock {p['stock']})")
            for k, p in self.productos.items()
        ]
        self.update()

    def cargar_tabla(self, e=None):
        try:
            ventas = api.get("/ventas", documento=self.txt_documento.value or "")
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.tabla.rows = [
            ft.DataRow(
                cells=[ft.DataCell(ft.Text(str(v))) for v in (
                    x["id_venta"], x["fecha_venta"], x["cliente"], x["documento"], gs(x["total"]))],
                on_select_change=lambda e, id_venta=x["id_venta"]: self.ver_detalle(id_venta),
            )
            for x in ventas
        ]
        self.update()

    # ---------- carrito ----------
    def agregar(self, e):
        producto = self.productos.get(self.dd_producto.value or "")
        if not producto:
            mostrar_error(self.page, "Seleccione un producto.")
            return
        if not (self.txt_cantidad.value or "").isdigit() or int(self.txt_cantidad.value) <= 0:
            mostrar_error(self.page, "La cantidad debe ser un número mayor que cero.")
            return
        self.carrito.append({
            "id_producto": producto["id_producto"],
            "descripcion": producto["descripcion"],
            "cantidad": int(self.txt_cantidad.value),
            "precio": producto["precio_venta"],
        })
        self.refrescar_carrito()

    def quitar(self, indice):
        self.carrito.pop(indice)
        self.refrescar_carrito()

    def refrescar_carrito(self):
        self.tabla_carrito.rows = [
            ft.DataRow(cells=[
                ft.DataCell(ft.Text(i["descripcion"])),
                ft.DataCell(ft.Text(str(i["cantidad"]))),
                ft.DataCell(ft.Text(gs(i["precio"]))),
                ft.DataCell(ft.Text(gs(i["precio"] * i["cantidad"]))),
                ft.DataCell(ft.IconButton(ft.Icons.DELETE, on_click=lambda e, n=n: self.quitar(n))),
            ])
            for n, i in enumerate(self.carrito)
        ]
        total = sum(i["precio"] * i["cantidad"] for i in self.carrito)
        self.lbl_total.value = f"Total (sin IVA): {gs(total)}"
        self.update()

    def limpiar(self, e):
        self.carrito = []
        self.dd_cliente.value = None
        self.dd_producto.value = None
        self.txt_cantidad.value = "1"
        self.refrescar_carrito()

    def registrar(self, e):
        if not self.dd_cliente.value:
            mostrar_error(self.page, "Seleccione un cliente.")
            return
        lineas = [{"id_producto": i["id_producto"], "cantidad": i["cantidad"]} for i in self.carrito]
        try:
            api.post("/ventas", {"id_cliente": int(self.dd_cliente.value), "lineas": lineas})
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        self.limpiar(None)
        self.cargar_opciones()  # el stock cambió
        self.cargar_tabla()

    # ---------- detalle ----------
    def ver_detalle(self, id_venta):
        try:
            venta = api.get(f"/ventas/{id_venta}")
        except RuntimeError as error:
            mostrar_error(self.page, str(error))
            return
        lineas = [
            ft.Text(f"{d['producto']}  x{d['cantidad']}  =  {gs(d['subtotal'])}")
            for d in venta["detalles"]
        ]
        self.page.show_dialog(
            ft.AlertDialog(
                title=ft.Text(f"Venta N° {venta['id_venta']} - {venta['cliente']}"),
                content=ft.Column(
                    lineas + [
                        ft.Divider(),
                        ft.Text(f"Subtotal: {gs(venta['subtotal'])}"),
                        ft.Text(f"IVA: {gs(venta['iva'])}"),
                        ft.Text(f"Total: {gs(venta['total'])}", weight=ft.FontWeight.BOLD),
                    ],
                    tight=True,
                ),
                actions=[ft.TextButton("Cerrar", on_click=lambda e: self.page.pop_dialog())],
            )
        )
