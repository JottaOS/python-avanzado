from database.seed import inicializar_db
from models.character import CharacterType, Difficulty
from models.move import MoveType
from services.character_service import CharacterService
from services.move_service import MoveService


def main():
    inicializar_db()

    personajes = CharacterService().buscar("")
    movimientos = MoveService().buscar("")
    assert len(personajes) == 11, f"Se esperaban 11 personajes, hay {len(personajes)}"
    assert len(movimientos) == 24, (
        f"Se esperaban 24 movimientos, hay {len(movimientos)}"
    )

    personaje = CharacterService().crear_personaje(
        "Test Fighter",
        CharacterType.SHOTO,
        10000,
        Difficulty.EASY,
        5000,
    )
    assert personaje.id is not None

    movimiento = MoveService().crear_movimiento(
        personaje.id,
        "Test Punch",
        MoveType.NORMAL,
        "LP",
        300,
        4,
    )
    assert movimiento.id is not None

    try:
        CharacterService().eliminar_personaje(personaje.id)
    except ValueError:
        pass
    else:
        raise AssertionError("No se bloqueó el borrado de un personaje con movimientos")

    MoveService().eliminar_movimiento(movimiento.id)
    CharacterService().eliminar_personaje(personaje.id)

    assert len(CharacterService().buscar("")) == 11
    assert len(MoveService().buscar("")) == 24
    print("OK: seed y CRUD funcionando correctamente.")


if __name__ == "__main__":
    main()
