import pytest
from database.config import Base, engine
from flask import Flask
from routes.ticket_routes import ticket_routes

app = Flask(__name__)
app.register_blueprint(ticket_routes)


@pytest.fixture
def client():
    Base.metadata.create_all(engine)
    with app.test_client() as client:
        yield client


def test_crear_y_editar_ticket(client):
    respuesta = client.post(
        "/tickets",
        json={
            "evento": "Concierto de rock",
            "asistente": "Juan Perez",
            "fecha_evento": "2026-12-20",
        },
    )
    assert respuesta.status_code == 201
    ticket = respuesta.get_json()
    assert ticket["evento"] == "Concierto de rock"

    editar = client.patch(f"/tickets/{ticket['id']}", json={"asistente": "Maria Lopez"})
    assert editar.status_code == 200
    assert editar.get_json()["asistente"] == "Maria Lopez"
    assert editar.get_json()["evento"] == "Concierto de rock"

    invalido = client.patch(f"/tickets/{ticket['id']}", json={"evento": ""})
    assert invalido.status_code == 400
    # el cambio inválido no quedó guardado
    guardado = client.get(f"/tickets/{ticket['id']}").get_json()
    assert guardado["evento"] == "Concierto de rock"


def test_crear_ticket_invalido(client):
    respuesta = client.post("/tickets", json={"evento": "Concierto"})
    assert respuesta.status_code == 400
