from datetime import date, datetime, time, timedelta

import pytest
from database import cargar_seed
from database.config import Base
from models.viaje import Viaje
from services import viaje_service
from services.viaje_service import ViajeService
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

"""
Implementación de Tests (15 pts): Desarrollar un conjunto de pruebas automatizadas utilizando
pytest ubicadas en la carpeta tests/. Las pruebas deben validar obligatoriamente el
correcto funcionamiento de las consultas principales del repositorio (especialmente el
filtro de salidas y llegadas pendientes del día) utilizando una base de datos de prueba
o SQLite en memoria.
"""

MAÑANA = datetime.combine(date.today() + timedelta(days=1), time(12, 0))  # noqa: DTZ011


@pytest.fixture
def engine(monkeypatch):
    # Base de datos simulada en memoria en lugar de MySQL
    engine = create_engine("sqlite://", poolclass=StaticPool)
    Base.metadata.create_all(engine)
    monkeypatch.setattr(cargar_seed, "engine", engine)
    monkeypatch.setattr(cargar_seed, "SessionLocal", sessionmaker(bind=engine))
    monkeypatch.setattr(viaje_service, "SessionLocal", sessionmaker(bind=engine))
    cargar_seed.inicializar_db()
    return engine


def buscar(engine, numero_viaje):
    with Session(engine) as session:
        return session.execute(
            select(Viaje).where(Viaje.numero_viaje == numero_viaje)
        ).scalar()


def test_crear_y_buscar_por_numero(engine):
    service = ViajeService()
    viaje = service.crear_viaje("S-999", "SALIDA", MAÑANA, "5", 1, 1)
    assert service.buscar_por_numero("S-999").id == viaje.id


def test_numero_duplicado(engine):
    with pytest.raises(ValueError):
        ViajeService.crear_viaje("S-999", "SALIDA", MAÑANA, "5", 1, 1)
