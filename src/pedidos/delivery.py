"""Tarifas de delivery por distrito, expresadas en soles."""

from decimal import Decimal
from unicodedata import combining, normalize

_TARIFAS = {
    "cercado": Decimal("5.50"),
    "yanahuara": Decimal("6.00"),
    "jose luis bustamante y rivero": Decimal("7.50"),
}


def validar_cantidad(cantidad: int) -> None:
    """Exige un entero positivo para cotizar."""
    if type(cantidad) is not int or cantidad <= 0:
        raise ValueError("La cantidad debe ser un entero positivo")


def calcular_costo_delivery(distrito: str, cantidad: int) -> Decimal:
    """Devuelve la tarifa fija del distrito."""
    validar_cantidad(cantidad)
    if not isinstance(distrito, str):
        raise ValueError("El distrito debe ser un texto")
    texto = normalize("NFKD", distrito.casefold())
    sin_acentos = "".join(caracter for caracter in texto if not combining(caracter))
    nombre = " ".join(sin_acentos.split())
    try:
        return _TARIFAS[nombre]
    except KeyError:
        raise ValueError("El distrito no tiene cobertura") from None
