import flet as ft
from services.viaje_service import ViajeService


class LlegadaView(ft.Column):
    def __init__(self):
        super().__init__(expand=True)
        self.service = ViajeService()

        self.btn_refrescar = ft.IconButton(
            icon=ft.Icons.REFRESH, on_click=self.refrescar_click
        )

        self.tabla = ft.DataTable(
            width=float("inf"),
            columns=[
                ft.DataColumn(label=ft.Text("Origen")),
                ft.DataColumn(label=ft.Text("Número de viaje")),
                ft.DataColumn(label=ft.Text("Hora de llegada")),
                ft.DataColumn(label=ft.Text("Empresa")),
                ft.DataColumn(label=ft.Text("Anden")),
            ],
            rows=[],
        )

        self.controls = [
            ft.Row(
                controls=[
                    ft.Text("Llegadas del día", size=24, weight=ft.FontWeight.BOLD),
                    self.btn_refrescar,
                ]
            ),
            ft.Column(
                controls=[self.tabla],
                scroll=ft.ScrollMode.ADAPTIVE,
                expand=True,
            ),
        ]

    def did_mount(self):
        self.refrescar()

    def refrescar(self):
        self.cargar_tabla(self.service.salidas_pendientes())

    def cargar_tabla(self, viajes):
        self.tabla.rows = [
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(destino.ciudad)),
                    ft.DataCell(ft.Text(viaje.numero_viaje)),
                    ft.DataCell(ft.Text(viaje.fecha_hora.strftime("%H:%M"))),
                    ft.DataCell(ft.Text(empresa.nombre)),
                    ft.DataCell(ft.Text(viaje.anden)),
                ],
            )
            for viaje, empresa, destino in viajes
        ]
        self.update()

    def refrescar_click(self, e):
        self.refrescar()
