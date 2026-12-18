"""Validaciones reutilizadas por varios servicios."""

ENTERO_MAXIMO = 2_147_483_647


def entero(valor, nombre: str) -> int:
    try:
        numero = int(valor)
    except (TypeError, ValueError):
        raise ValueError(f"El campo {nombre} debe ser un número entero.") from None
    if abs(numero) > ENTERO_MAXIMO:
        raise ValueError(f"El campo {nombre} es demasiado grande.")
    return numero


def texto(datos: dict, campo: str, nombre: str, largo_maximo: int) -> str:
    """Devuelve el texto sin espacios extremos; exige que no esté vacío."""
    valor = (datos.get(campo) or "").strip()
    if not valor:
        raise ValueError(f"El campo {nombre} es obligatorio.")
    if len(valor) > largo_maximo:
        raise ValueError(
            f"El campo {nombre} admite como máximo {largo_maximo} caracteres."
        )
    return valor
