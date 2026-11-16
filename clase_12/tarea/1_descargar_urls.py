import time
from concurrent.futures import ThreadPoolExecutor
from os import cpu_count

import requests

URLS = [
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.github.com",
    "https://www.mozilla.org",
    "https://httpbin.org/delay/1",
    "https://docs.python.org/3/",
    "https://pypi.org",
    "https://www.djangoproject.com",
    "https://flask.palletsprojects.com",
    "https://fastapi.tiangolo.com",
    "https://numpy.org",
    "https://pandas.pydata.org",
    "https://matplotlib.org",
    "https://python-pillow.org",
    "https://requests.readthedocs.io",
    "https://www.sqlalchemy.org",
    "https://docs.aiohttp.org",
    "https://www.gnu.org",
    "https://www.kernel.org",
    "https://www.debian.org",
    "https://ubuntu.com",
    "https://www.apache.org",
    "https://www.w3.org",
    "https://developer.mozilla.org",
    "https://stackoverflow.com",
]


def descargar(url):
    """Descarga una página y devuelve su tamaño en bytes."""
    try:
        return len(requests.get(url, timeout=10).content)
    except requests.RequestException:
        return 0


def secuencial(urls):
    return [descargar(url) for url in urls]


def hilos(urls):
    # Herramienta: ThreadPoolExecutor (hilos).
    # Descargar es una tarea de E/S: el programa pasa casi todo el tiempo
    # esperando la red, no usando la CPU. Mientras un hilo espera, el GIL se
    # libera y otro hilo puede lanzar su descarga, así que las esperas se
    # solapan. Procesos serían un desperdicio (no hay cálculo que repartir).
    # Se limita con cpu_count para no saturar la PC.
    with ThreadPoolExecutor(max_workers=cpu_count()) as executor:
        return list(executor.map(descargar, urls))


def medir(nombre, funcion, *args):
    inicio = time.time()
    funcion(*args)
    duracion = time.time() - inicio
    print(f"{nombre:<30} {duracion:8.3f} s")
    return duracion


if __name__ == "__main__":
    print(f"=== Descargar {len(URLS)} URLs (hilos: {cpu_count()}) ===")
    t_seq = medir("Secuencial", secuencial, URLS)
    t_par = medir("ThreadPoolExecutor", hilos, URLS)
    print(f"Speedup: {t_seq / t_par:.2f}x")
