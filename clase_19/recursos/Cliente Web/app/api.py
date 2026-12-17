import requests

from app.config import API_URL


class ApiError(Exception):
    """Error devuelto por la API o por no poder conectarse con ella."""


def pedir(metodo: str, ruta: str, **kwargs):
    try:
        respuesta = requests.request(metodo, f"{API_URL}{ruta}", timeout=10, **kwargs)
    except requests.RequestException:
        raise ApiError("No se pudo conectar con la API.")
    if not respuesta.ok:
        try:
            mensaje = respuesta.json().get("error")
        except ValueError:
            mensaje = None
        raise ApiError(mensaje or f"Error {respuesta.status_code} de la API.")
    return respuesta.json() if respuesta.content else None


def get(ruta, **params):
    return pedir("GET", ruta, params=params)


def post(ruta, datos):
    return pedir("POST", ruta, json=datos)


def put(ruta, datos):
    return pedir("PUT", ruta, json=datos)


def delete(ruta):
    return pedir("DELETE", ruta)
