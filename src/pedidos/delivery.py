"""Tarifas de delivery por distrito, expresadas en soles."""

from decimal import Decimal
from unicodedata import normalize

_TARIFAS = {
    "cercado": Decimal("5.50"),
    "yanahuara": Decimal("6.00"),
    "jose luis bustamante y rivero": Decimal("7.50"),
}


def calcular_costo_delivery(distrito: str, cantidad: int) -> Decimal:
    """Devuelve la tarifa fija del distrito."""
    if not isinstance(distrito, str):
        raise ValueError("El distrito debe ser un texto")
    texto = normalize("NFKD", distrito.casefold())
    nombre = " ".join(texto.encode("ascii", "ignore").decode("ascii").split())
    try:
        return _TARIFAS[nombre]
    except KeyError:
        raise ValueError("El distrito no tiene cobertura") from None
