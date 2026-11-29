import json
from pathlib import Path

from database.config import Base, SessionLocal, engine
from models.destino import Destino
from models.empresa import Empresa
from models.viaje import Viaje
from sqlalchemy import select

SEED_PATH = Path(__file__).resolve().parent.parent / "data" / "seed_data.json"


def seed():
    with SessionLocal() as db:
        # validar si se ejecutó antes
        if db.execute(select(Empresa)).first():
            print("ya se ejecutó antes el seed")
            return

        with SEED_PATH.open(encoding="UTF-8") as seed_file:
            datos = json.load(seed_file)

        empresas = [
            Empresa(id=empresa["id"], nombre=empresa["nombre"], ruc=empresa["ruc"])
            for empresa in datos["empresas"]
        ]

        destinos = [
            Destino(
                id=destino["id"], nombre=destino["nombre"], ciudad=destino["ciudad"]
            )
            for destino in datos["destinos"]
        ]

        viajes = [
            Viaje(
                id=viaje["id"],
                numero_viaje=viaje["numero_viaje"],
                tipo=viaje["tipo"],
                fecha_hora=viaje["fecha_hora"],
                anden=viaje["anden"],
                empresa_id=viaje["empresa_id"],
                destino_id=viaje["destino_id"],
            )
            for viaje in datos["viajes"]
        ]

        db.add_all(empresas)
        db.add_all(destinos)
        db.add_all(viajes)
        db.commit()


def inicializar_db():
    Base.metadata.create_all(engine)
    seed()
