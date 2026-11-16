from DAOs.character_dao import CharacterDAO
from DAOs.move_dao import MoveDAO
from database.config import SessionLocal
from models.character import Character, CharacterType, Difficulty


class CharacterService:
    def validar_datos(
        self,
        name: str,
        character_type: CharacterType,
        health: int,
        difficulty: Difficulty,
        max_damage_combo: int,
    ):
        if not name or not name.strip():
            raise ValueError("El nombre del personaje es obligatorio.")
        if character_type is None:
            raise ValueError("Seleccione un tipo de personaje.")
        if health <= 0:
            raise ValueError("La salud debe ser mayor que cero.")
        if difficulty is None:
            raise ValueError("Seleccione una dificultad.")
        if max_damage_combo < 0:
            raise ValueError("El daño máximo del combo no puede ser negativo.")

    def crear_personaje(
        self,
        name: str,
        character_type: CharacterType,
        health: int,
        difficulty: Difficulty,
        max_damage_combo: int,
    ):
        self.validar_datos(name, character_type, health, difficulty, max_damage_combo)
        character = Character(
            name=name.strip(),
            type=character_type,
            health=health,
            difficulty=difficulty,
            max_damage_combo=max_damage_combo,
        )
        with SessionLocal() as db:
            return CharacterDAO(db).crear(character)

    def editar_personaje(
        self,
        id_character: int,
        name: str,
        character_type: CharacterType,
        health: int,
        difficulty: Difficulty,
        max_damage_combo: int,
    ):
        self.validar_datos(name, character_type, health, difficulty, max_damage_combo)
        with SessionLocal() as db:
            dao = CharacterDAO(db)
            character = dao.obtener(id_character)
            if not character:
                raise ValueError("Personaje no encontrado.")
            character.name = name.strip()
            character.type = character_type
            character.health = health
            character.difficulty = difficulty
            character.max_damage_combo = max_damage_combo
            return dao.editar(character)

    def buscar(self, texto: str):
        with SessionLocal() as db:
            return CharacterDAO(db).listar(texto)

    def eliminar_personaje(self, id_character: int):
        with SessionLocal() as db:
            dao = CharacterDAO(db)
            character = dao.obtener(id_character)
            if not character:
                raise ValueError("Personaje no encontrado.")
            if MoveDAO(db).listar_por_personaje(id_character):
                raise ValueError(
                    "No se puede eliminar el personaje porque tiene "
                    "movimientos asociados. Elimine primero sus movimientos."
                )
            return dao.eliminar(character)
