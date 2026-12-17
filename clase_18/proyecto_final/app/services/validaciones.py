"""Validaciones de formularios reutilizables por todos los services."""

from app.excepciones import ErrorValidacion


def texto(datos: dict, campo: str, etiqueta: str, maximo: int) -> str:
    valor = datos.get(campo, "").strip()
    if not valor:
        raise ErrorValidacion(f"El campo {etiqueta} es obligatorio.")
    if len(valor) > maximo:
        raise ErrorValidacion(f"El campo {etiqueta} admite hasta {maximo} caracteres.")
    return valor


def entero(datos: dict, campo: str, etiqueta: str, minimo: int, maximo: int) -> int:
    try:
        valor = int(datos.get(campo, ""))
    except ValueError:
        raise ErrorValidacion(
            f"El campo {etiqueta} debe ser un número entero."
        ) from None
    if not minimo <= valor <= maximo:
        raise ErrorValidacion(
            f"El campo {etiqueta} debe estar entre {minimo} y {maximo}."
        )
    return valor
