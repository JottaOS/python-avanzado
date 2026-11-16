from models.character import Character
from sqlalchemy import select
from sqlalchemy.orm import Session


class CharacterDAO:
    def __init__(self, db: Session):
        self.db = db

    def listar(self, filtro: str = ""):
        stmt = select(Character)
        if filtro.strip():
            stmt = stmt.where(Character.name.ilike(f"%{filtro.strip()}%"))
        stmt = stmt.order_by(Character.name)
        return self.db.execute(stmt).scalars().all()

    def crear(self, character: Character):
        self.db.add(character)
        self.db.commit()
        self.db.refresh(character)
        return character

    def obtener(self, id_character: int):
        return self.db.get(Character, id_character)

    def editar(self, character: Character):
        self.db.commit()
        self.db.refresh(character)
        return character

    def eliminar(self, character: Character):
        self.db.delete(character)
        self.db.commit()
        return character
