import pytest
import requests
from rick_and_morty.personajes import buscar_personajes


class RespuestaFalsa:
    def __init__(self, datos, status_code=200):
        self.datos = datos
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.exceptions.HTTPError(f"Error {self.status_code}")

    def json(self):
        return self.datos


@pytest.fixture
def datos():
    return {
        "info": {"next": None},
        "results": [
            {
                "name": "Rick Sanchez",
                "status": "Alive",
                "species": "Human",
                "gender": "Male",
                "origin": {"name": "Earth (C-137)"},
                "location": {"name": "Citadel of Ricks"},
                "episode": ["ep1", "ep2", "ep3"],
            }
        ],
    }


def test_buscar_personajes(monkeypatch, datos):
    monkeypatch.setattr(
        requests, "get", lambda url, params, timeout: RespuestaFalsa(datos)
    )
    df = buscar_personajes("Rick")
    assert len(df) == 1
    assert df.iloc[0]["Nombre"] == "Rick Sanchez"
    assert df.iloc[0]["Estado"] == "Alive"
    assert df.iloc[0]["Especie"] == "Human"
    assert df.iloc[0]["Origen"] == "Earth (C-137)"
    assert df.iloc[0]["Ubicación"] == "Citadel of Ricks"
    assert df.iloc[0]["Número de episodios"] == 3


def test_buscar_personajes_varias_paginas(monkeypatch, datos):
    pagina_1 = {"info": {"next": "pagina 2"}, "results": datos["results"]}
    respuestas = [RespuestaFalsa(pagina_1), RespuestaFalsa(datos)]
    monkeypatch.setattr(requests, "get", lambda url, params, timeout: respuestas.pop(0))
    df = buscar_personajes("Rick")
    assert len(df) == 2


@pytest.mark.parametrize(
    "status_code, mensaje",
    [
        (404, "No se encontraron personajes con ese nombre."),
        (500, "Error HTTP 500: Error 500"),
    ],
)
def test_buscar_personajes_error_http(monkeypatch, capsys, status_code, mensaje):
    monkeypatch.setattr(
        requests, "get", lambda url, params, timeout: RespuestaFalsa({}, status_code)
    )
    assert buscar_personajes("Rick") is None
    assert capsys.readouterr().out.strip() == mensaje


def test_buscar_personajes_error_conexion(monkeypatch, capsys):
    def sin_conexion(url, params, timeout):
        raise requests.exceptions.ConnectionError("Sin conexión")

    monkeypatch.setattr(requests, "get", sin_conexion)
    assert buscar_personajes("Rick") is None
    assert (
        capsys.readouterr().out.strip()
        == "Error al realizar la solicitud: Sin conexión"
    )
