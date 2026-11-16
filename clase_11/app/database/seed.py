from models.character import Character, CharacterType, Difficulty
from models.move import Move, MoveType
from sqlalchemy import select

from database.config import Base, SessionLocal, engine


def seed():
    with SessionLocal() as db:
        if db.execute(select(Character)).first():
            return

        personajes = [
            Character(
                name="Luke",
                type=CharacterType.SHOTO,
                health=10000,
                difficulty=Difficulty.MEDIUM,
                max_damage_combo=6150,
            ),
            Character(
                name="Ryu",
                type=CharacterType.SHOTO,
                health=10000,
                difficulty=Difficulty.EASY,
                max_damage_combo=7050,
            ),
            Character(
                name="Akuma",
                type=CharacterType.SHOTO,
                health=9000,
                difficulty=Difficulty.HARD,
                max_damage_combo=6800,
            ),
            Character(
                name="Juri",
                type=CharacterType.RUSHDOWN,
                health=10000,
                difficulty=Difficulty.HARD,
                max_damage_combo=6500,
            ),
            Character(
                name="Zangief",
                type=CharacterType.GRAPPLER,
                health=11000,
                difficulty=Difficulty.EASY,
                max_damage_combo=6400,
            ),
            Character(
                name="Cammy",
                type=CharacterType.RUSHDOWN,
                health=10000,
                difficulty=Difficulty.MEDIUM,
                max_damage_combo=6730,
            ),
            Character(
                name="Marisa",
                type=CharacterType.BRAWLER,
                health=10500,
                difficulty=Difficulty.EASY,
                max_damage_combo=6900,
            ),
            Character(
                name="JP",
                type=CharacterType.ZONER,
                health=10000,
                difficulty=Difficulty.HARD,
                max_damage_combo=6600,
            ),
            Character(
                name="Sagat",
                type=CharacterType.SHOTO,
                health=10000,
                difficulty=Difficulty.MEDIUM,
                max_damage_combo=6850,
            ),
            Character(
                name="Guile",
                type=CharacterType.ZONER,
                health=10000,
                difficulty=Difficulty.EASY,
                max_damage_combo=7250,
            ),
            Character(
                name="Ingrid",
                type=CharacterType.ZONER,
                health=10000,
                difficulty=Difficulty.EASY,
                max_damage_combo=8000,
            ),
        ]
        db.add_all(personajes)
        db.flush()

        personajes_por_nombre = {personaje.name: personaje for personaje in personajes}
        movimientos = [
            Move(
                id_character=personajes_por_nombre["Luke"].id,
                name="Light Punch",
                type=MoveType.NORMAL,
                command="LP",
                damage=300,
                startup_frames=4,
            ),
            Move(
                id_character=personajes_por_nombre["Luke"].id,
                name="Flash Knuckle",
                type=MoveType.SPECIAL,
                command="QCF + P",
                damage=800,
                startup_frames=15,
            ),
            Move(
                id_character=personajes_por_nombre["Ryu"].id,
                name="Heavy Kick",
                type=MoveType.NORMAL,
                command="HK",
                damage=500,
                startup_frames=9,
            ),
            Move(
                id_character=personajes_por_nombre["Ryu"].id,
                name="Hadoken",
                type=MoveType.SPECIAL,
                command="QCF + P",
                damage=700,
                startup_frames=16,
            ),
            Move(
                id_character=personajes_por_nombre["Akuma"].id,
                name="Gohadoken",
                type=MoveType.SPECIAL,
                command="QCF + P",
                damage=800,
                startup_frames=15,
            ),
            Move(
                id_character=personajes_por_nombre["Akuma"].id,
                name="Raging Demon",
                type=MoveType.SUPER,
                command="2x QCF + P",
                damage=3000,
                startup_frames=9,
            ),
            Move(
                id_character=personajes_por_nombre["Juri"].id,
                name="Fuhajin",
                type=MoveType.SPECIAL,
                command="QCF + K",
                damage=600,
                startup_frames=14,
            ),
            Move(
                id_character=personajes_por_nombre["Juri"].id,
                name="Shippukyaku",
                type=MoveType.SPECIAL,
                command="QCB + K",
                damage=900,
                startup_frames=12,
            ),
            Move(
                id_character=personajes_por_nombre["Zangief"].id,
                name="Double Lariat",
                type=MoveType.SPECIAL,
                command="PPP",
                damage=900,
                startup_frames=11,
            ),
            Move(
                id_character=personajes_por_nombre["Zangief"].id,
                name="Spinning Piledriver",
                type=MoveType.THROW,
                command="360 + P",
                damage=1800,
                startup_frames=5,
            ),
            Move(
                id_character=personajes_por_nombre["Cammy"].id,
                name="Spiral Arrow",
                type=MoveType.SPECIAL,
                command="QCF + K",
                damage=800,
                startup_frames=12,
            ),
            Move(
                id_character=personajes_por_nombre["Cammy"].id,
                name="Cannon Spike",
                type=MoveType.SPECIAL,
                command="DP + K",
                damage=1000,
                startup_frames=7,
            ),
            Move(
                id_character=personajes_por_nombre["Marisa"].id,
                name="Gladius",
                type=MoveType.SPECIAL,
                command="QCF + P",
                damage=1200,
                startup_frames=20,
            ),
            Move(
                id_character=personajes_por_nombre["Marisa"].id,
                name="Scutum",
                type=MoveType.SPECIAL,
                command="QCB + P",
                damage=0,
                startup_frames=10,
            ),
            Move(
                id_character=personajes_por_nombre["JP"].id,
                name="Triglav",
                type=MoveType.SPECIAL,
                command="QCF + P",
                damage=900,
                startup_frames=24,
            ),
            Move(
                id_character=personajes_por_nombre["JP"].id,
                name="Departure",
                type=MoveType.SPECIAL,
                command="QCB + P",
                damage=700,
                startup_frames=18,
            ),
            Move(
                id_character=personajes_por_nombre["Sagat"].id,
                name="Tiger Shot",
                type=MoveType.SPECIAL,
                command="QCF + P",
                damage=700,
                startup_frames=15,
            ),
            Move(
                id_character=personajes_por_nombre["Sagat"].id,
                name="Tiger Uppercut",
                type=MoveType.SPECIAL,
                command="DP + P",
                damage=1100,
                startup_frames=6,
            ),
            Move(
                id_character=personajes_por_nombre["Guile"].id,
                name="Sonic Boom",
                type=MoveType.SPECIAL,
                command="QCB + P",
                damage=700,
                startup_frames=12,
            ),
            Move(
                id_character=personajes_por_nombre["Guile"].id,
                name="Flash Kick",
                type=MoveType.SPECIAL,
                command="Charge Down, Up + K",
                damage=1000,
                startup_frames=8,
            ),
            Move(
                id_character=personajes_por_nombre["Ingrid"].id,
                name="Sun Flare",
                type=MoveType.SPECIAL,
                command="QCF + P",
                damage=800,
                startup_frames=14,
            ),
            Move(
                id_character=personajes_por_nombre["Ingrid"].id,
                name="Sun Rise",
                type=MoveType.SPECIAL,
                command="DP + P",
                damage=900,
                startup_frames=7,
            ),
            Move(
                id_character=personajes_por_nombre["Ryu"].id,
                name="Shoryuken",
                type=MoveType.SPECIAL,
                command="DP + P",
                damage=1100,
                startup_frames=5,
            ),
            Move(
                id_character=personajes_por_nombre["Juri"].id,
                name="Sakkai Fuhazan",
                type=MoveType.SUPER,
                command="2x QCF + K",
                damage=2600,
                startup_frames=12,
            ),
        ]
        db.add_all(movimientos)
        db.commit()


def inicializar_db():
    Base.metadata.create_all(bind=engine)
    seed()
