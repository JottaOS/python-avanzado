from models.character import Character
from models.move import Move
from sqlalchemy import or_, select
from sqlalchemy.orm import Session


class MoveDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self, filtro: str = "", id_character: int | None = None):
        stmt = select(Move, Character).join(
            Character, Move.id_character == Character.id
        )
        if id_character is not None:
            stmt = stmt.where(Move.id_character == id_character)
        if filtro.strip():
            patron = f"%{filtro.strip()}%"
            stmt = stmt.where(or_(Move.name.ilike(patron), Move.command.ilike(patron)))
        stmt = stmt.order_by(Character.name, Move.name)
        return self.db.execute(stmt).all()

    def listar_por_personaje(self, id_character: int):
        return self.listar(id_character=id_character)

    def crear(self, move: Move):
        self.db.add(move)
        self.db.commit()
        self.db.refresh(move)
        return move

    def obtener(self, id_move: int):
        return self.db.get(Move, id_move)

    def editar(self, move: Move):
        self.db.commit()
        self.db.refresh(move)
        return move

    def eliminar(self, move: Move):
        self.db.delete(move)
        self.db.commit()
        return move
