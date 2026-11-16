import time
from multiprocessing import Pool, cpu_count
from pathlib import Path

from PIL import Image, ImageFilter

CARPETA = Path(__file__).parent
ENTRADA = CARPETA / "imagenes"
SALIDA = CARPETA / "salida"


def procesar(ruta):
    """Aplica 2 filtros de Pillow: desenfoque gaussiano y detección de bordes."""
    img = Image.open(ruta)
    img.filter(ImageFilter.GaussianBlur(8)).save(SALIDA / f"blur_{ruta.name}")
    img.filter(ImageFilter.FIND_EDGES).save(SALIDA / f"bordes_{ruta.name}")


def secuencial(rutas):
    for ruta in rutas:
        procesar(ruta)


def procesos(rutas):
    # Herramienta: multiprocessing.Pool (paralelismo con procesos).
    # Aplicar filtros es cálculo sobre millones de píxeles (CPU) y cada
    # imagen es independiente, así que se reparte una imagen por proceso
    # en núcleos distintos. Se limita con cpu_count para no saturar la PC.
    with Pool(processes=cpu_count()) as pool:
        pool.map(procesar, rutas)


def medir(nombre, funcion, *args):
    inicio = time.time()
    funcion(*args)
    duracion = time.time() - inicio
    print(f"{nombre:<30} {duracion:8.3f} s")
    return duracion


if __name__ == "__main__":
    SALIDA.mkdir(exist_ok=True)
    rutas = sorted(ENTRADA.glob("*.jpg"))
    print(f"=== {len(rutas)} imágenes x 2 filtros (procesos: {cpu_count()}) ===")
    t_seq = medir("Secuencial", secuencial, rutas)
    t_par = medir("Pool.map", procesos, rutas)
    print(f"Speedup: {t_seq / t_par:.2f}x")
