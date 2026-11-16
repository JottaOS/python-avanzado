import asyncio
import time

import aiohttp
import requests

# 40 solicitudes a la misma API que se usó en clase.
URLS = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 41)]


def secuencial(urls):
    return [requests.get(url, timeout=10).json() for url in urls]


async def solicitar(session, url):
    async with session.get(url) as resp:
        return await resp.json()


async def asincrono(urls):
    # Herramienta: asyncio + aiohttp (asincronía).
    # Cada solicitud es E/S (esperar la respuesta del servidor). Con async
    # un solo hilo lanza las 40 solicitudes y atiende cada respuesta cuando
    # llega, sin crear hilos ni procesos. Es la opción más ligera para
    # muchas solicitudes pequeñas a una API.
    async with aiohttp.ClientSession() as session:
        return await asyncio.gather(*(solicitar(session, url) for url in urls))


def medir(nombre, funcion, *args):
    inicio = time.time()
    funcion(*args)
    duracion = time.time() - inicio
    print(f"{nombre:<30} {duracion:8.3f} s")
    return duracion


if __name__ == "__main__":
    print(f"=== {len(URLS)} solicitudes HTTP ===")
    t_seq = medir("Secuencial", secuencial, URLS)
    t_par = medir("asyncio + aiohttp", lambda u: asyncio.run(asincrono(u)), URLS)
    print(f"Speedup: {t_seq / t_par:.2f}x")
