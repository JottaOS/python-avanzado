import math
import random
import time
from multiprocessing import Pool, cpu_count

N = 2_000_000


def log_cuadrado(n):
    """Logaritmo natural del cuadrado de n."""
    return math.log(n**2)


def secuencial(datos):
    return [log_cuadrado(n) for n in datos]


def procesos(datos):
    # Herramienta: multiprocessing.Pool (paralelismo con procesos).
    # Es una tarea de CPU pura y cada elemento es independiente. Con hilos
    # el GIL solo deja ejecutar Python en un núcleo a la vez, así que no
    # habría mejora; con procesos cada uno tiene su propio intérprete y usa
    # un núcleo distinto. chunksize grande reduce el costo de enviar
    # 2 millones de números entre procesos.
    # Resultado observado: ln(x^2) es tan barato (~80 ns por número) que
    # copiar los datos a los procesos y de vuelta cuesta más que el cálculo,
    # por eso Pool puede salir igual o más lento que secuencial. El
    # paralelismo conviene cuando el trabajo por elemento es pesado.
    with Pool(processes=cpu_count()) as pool:
        return pool.map(log_cuadrado, datos, chunksize=N // cpu_count())


def medir(nombre, funcion, *args):
    inicio = time.time()
    funcion(*args)
    duracion = time.time() - inicio
    print(f"{nombre:<30} {duracion:8.3f} s")
    return duracion


if __name__ == "__main__":
    # uniform(1, ...) evita log(0).
    datos = [random.uniform(1, 10_000) for _ in range(N)]
    print(f"=== ln(x^2) de {N:,} números (procesos: {cpu_count()}) ===")
    t_seq = medir("Secuencial", secuencial, datos)
    t_par = medir("Pool.map", procesos, datos)
    print(f"Speedup: {t_seq / t_par:.2f}x")
