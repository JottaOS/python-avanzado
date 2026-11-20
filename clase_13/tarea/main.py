import io

import flet as ft
import seaborn as sns
from matplotlib.figure import Figure

sns.set_style("darkgrid")


def a_png(dibujar, titulo):
    # Figure sin pyplot
    fig = Figure(figsize=(6.4, 3.8), dpi=110)
    ax = fig.subplots()
    dibujar(ax)
    ax.set_title(titulo)
    fig.tight_layout()
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png")
    return ft.Image(src=buffer.getvalue(), fit=ft.BoxFit.CONTAIN)


def vista(titulo, graficos):
    return ft.Column(
        controls=[
            ft.Text(titulo, size=24, weight=ft.FontWeight.BOLD),
            ft.ResponsiveRow(
                [
                    ft.Card(
                        col={"xs": 12, "lg": 6},
                        content=ft.Container(padding=12, content=g),
                    )
                    for g in graficos
                ]
            ),
        ],
        scroll=ft.ScrollMode.AUTO,
    )


def main(page: ft.Page):
    page.title = "Dashboard Seaborn"
    tips = sns.load_dataset("tips")
    penguins = sns.load_dataset("penguins")

    vista_tips = vista(
        "Propinas (tips)",
        [
            a_png(
                lambda ax: sns.barplot(data=tips, x="day", y="total_bill", ax=ax),
                "Cuenta promedio por día",
            ),
            a_png(
                lambda ax: sns.scatterplot(
                    data=tips, x="total_bill", y="tip", hue="time", ax=ax
                ),
                "Propina según cuenta",
            ),
        ],
    )
    vista_penguins = vista(
        "Pingüinos (penguins)",
        [
            a_png(
                lambda ax: sns.histplot(
                    data=penguins, x="flipper_length_mm", hue="species", ax=ax
                ),
                "Largo de aleta por especie",
            ),
            a_png(
                lambda ax: sns.boxplot(
                    data=penguins, x="species", y="body_mass_g", ax=ax
                ),
                "Masa corporal por especie",
            ),
        ],
    )

    page.add(
        ft.Tabs(
            content=ft.Column(
                controls=[
                    ft.TabBar(
                        tabs=[
                            ft.Tab(label="Propinas", icon=ft.Icons.RESTAURANT),
                            ft.Tab(label="Pingüinos", icon=ft.Icons.PETS),
                        ]
                    ),
                    ft.TabBarView(controls=[vista_tips, vista_penguins], expand=True),
                ],
                expand=True,
            ),
            length=2,
            expand=True,
        )
    )


if __name__ == "__main__":
    ft.run(main)
