"""Genera assets/icono.ico (un carrito simple dibujado con Pillow). Reemplazable por cualquier .ico propio."""
from pathlib import Path

from PIL import Image, ImageDraw

salida = Path(__file__).parent / "assets" / "icono.ico"
salida.parent.mkdir(exist_ok=True)

img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle((8, 8, 248, 248), radius=48, fill=(13, 110, 253))
d.line((50, 70, 82, 70, 100, 160, 195, 160), fill="white", width=14, joint="curve")
d.polygon((88, 90, 205, 90, 190, 148, 100, 148), fill="white")
d.ellipse((98, 178, 128, 208), fill="white")
d.ellipse((168, 178, 198, 208), fill="white")
img.save(salida, sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print(f"Icono creado en {salida}")
