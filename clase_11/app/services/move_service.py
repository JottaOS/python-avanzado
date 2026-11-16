from DAOs.character_dao import CharacterDAO
from DAOs.move_dao import MoveDAO
from database.config import SessionLocal
from models.move import Move, MoveType


class MoveService:
    def validar_datos(
        self,
        name: str,
        move_type: MoveType,
        command: str,
        damage: int,
        startup_frames: int,
    ):
        if not name or not name.strip():
            raise ValueError("El nombre del movimiento es obligatorio.")
        if move_type is None:
            raise ValueError("Seleccione un tipo de movimiento.")
        if not command or not command.strip():
            raise ValueError("El comando del movimiento es obligatorio.")
        if damage < 0:
            raise ValueError("El daño no puede ser negativo.")
        if startup_frames <= 0:
            raise ValueError("El startup debe ser mayor que cero.")

    def _obtener_personaje(self, db, id_character: int):
        character = CharacterDAO(db).obtener(id_character)
        if not character:
            raise ValueError("Seleccione un personaje válido.")
        return character

    def crear_movimiento(
        self,
        id_character: int,
        name: str,
        move_type: MoveType,
        command: str,
        damage: int,
        startup_frames: int,
    ):
        self.validar_datos(name, move_type, command, damage, startup_frames)
        with SessionLocal() as db:
            self._obtener_personaje(db, id_character)
            move = Move(
                id_character=id_character,
                name=name.strip(),
                type=move_type,
                command=command.strip(),
                damage=damage,
                startup_frames=startup_frames,
            )
            return MoveDAO(db).crear(move)

    def editar_movimiento(
        self,
        id_move: int,
        id_character: int,
        name: str,
        move_type: MoveType,
        command: str,
        damage: int,
        startup_frames: int,
    ):
        self.validar_datos(name, move_type, command, damage, startup_frames)
        with SessionLocal() as db:
            dao = MoveDAO(db)
            move = dao.obtener(id_move)
            if not move:
                raise ValueError("Movimiento no encontrado.")
            self._obtener_personaje(db, id_character)
            move.id_character = id_character
            move.name = name.strip()
            move.type = move_type
            move.command = command.strip()
            move.damage = damage
            move.startup_frames = startup_frames
            return dao.editar(move)

    def buscar(self, texto: str = "", id_character: int | None = None):
        with SessionLocal() as db:
            return MoveDAO(db).listar(texto, id_character)

    def personajes(self):
        with SessionLocal() as db:
            return CharacterDAO(db).listar()

    def eliminar_movimiento(self, id_move: int):
        with SessionLocal() as db:
            dao = MoveDAO(db)
            move = dao.obtener(id_move)
            if not move:
                raise ValueError("Movimiento no encontrado.")
            return dao.eliminar(move)
