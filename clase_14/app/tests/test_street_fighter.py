import matplotlib.pyplot as plt
import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool
from street_fighter import graph, queries, seed
from street_fighter.database import Base
from street_fighter.models import Character


@pytest.fixture
def engine(monkeypatch):
    # Base de datos simulada en memoria en lugar de MySQL
    engine = create_engine("sqlite://", poolclass=StaticPool)
    Base.metadata.create_all(engine)
    monkeypatch.setattr(seed, "engine", engine)
    monkeypatch.setattr(queries, "engine", engine)
    monkeypatch.setattr(graph, "engine", engine)
    return engine


def buscar(engine, nombre):
    with Session(engine) as session:
        return session.execute(
            select(Character).where(Character.name == nombre)
        ).scalar()


def test_seed(engine):
    seed.seed()
    with Session(engine) as session:
        assert len(session.execute(select(Character)).all()) == 11
    ryu = buscar(engine, "Ryu")
    assert ryu.health == 10000
    assert ryu.max_damage_combo == 7050


def test_queries_select(engine, capsys):
    queries.queries()
    salida = capsys.readouterr().out
    assert "Character: Luke" in salida
    assert "Character: Ryu" in salida
    assert "Character: Akuma" in salida
    assert "Character: Sagat" in salida


@pytest.mark.parametrize(
    "nombre, health, max_damage_combo",
    [("Ryu", 10250, 7150), ("Zangief", 11250, 6500), ("Luke", 10000, 6150)],
)
def test_queries_update(engine, nombre, health, max_damage_combo):
    queries.queries()
    personaje = buscar(engine, nombre)
    assert personaje.health == health
    assert personaje.max_damage_combo == max_damage_combo


def test_queries_delete(engine):
    queries.queries()
    assert buscar(engine, "Ingrid") is None


def test_graph(engine, monkeypatch):
    monkeypatch.setattr(plt, "show", lambda: None)
    seed.seed()
    graph.graph()
    alturas = [barra.get_height() for barra in plt.gca().patches]
    assert alturas == [4, 3, 2, 1, 1]
