"""Escenarios de aceptación de la cotización de delivery."""

from decimal import Decimal

import pytest

from src.pedidos.dominio import Cliente, Picanteria, Plato


@pytest.fixture
def pedido():
    cliente = Cliente("Cliente ficticio", "000000000", "Cercado")
    local = Picanteria("Local ficticio", "Calle ficticia", "Cercado", "000000000")
    pedido = cliente.realizar_pedido(local)
    pedido.agregar_linea(Plato("Rocoto relleno", "", Decimal("20.00"), 10), 2)
    return pedido


@pytest.fixture
def calcular():
    from src.pedidos.delivery import calcular_costo_delivery

    return calcular_costo_delivery


@pytest.mark.parametrize(
    ("distrito", "tarifa"),
    [
        ("Cercado", "5.50"),
        ("Yanahuara", "6.00"),
        (" JOSE LUIS  BUSTAMANTE Y RIVERO ", "7.50"),
        ("José Luis Bustamante y Rivero", "7.50"),
    ],
)
def test_tarifa_fija_por_distrito(calcular, distrito, tarifa):
    assert calcular(distrito, 2) == Decimal(tarifa)


@pytest.mark.parametrize("distrito", ["Sin cobertura", " ", None])
def test_distrito_invalido(calcular, distrito):
    with pytest.raises(ValueError, match="distrito"):
        calcular(distrito, 1)


@pytest.mark.parametrize("cantidad", [0, -1, 1.5, True])
def test_cantidad_invalida(calcular, cantidad):
    with pytest.raises(ValueError, match="cantidad"):
        calcular("Cercado", cantidad)


def test_cotizacion_idempotente(pedido):
    assert pedido.cotizar_delivery() == Decimal("45.50")
    assert pedido.cotizar_delivery() == Decimal("45.50")
    assert pedido.costo_delivery == Decimal("5.50")


@pytest.mark.parametrize("problema", ["vacio", "cantidad", "distrito"])
def test_fallo_conserva_cotizacion_previa(pedido, problema):
    pedido.costo_delivery = Decimal("2.00")
    pedido.calcular_total()
    if problema == "vacio":
        pedido.lineas.clear()
    elif problema == "cantidad":
        pedido.agregar_linea(pedido.lineas[0].plato, 1)
        pedido.lineas[1].cantidad = 0
    else:
        pedido.cliente.distrito = "Sin cobertura"
    with pytest.raises(ValueError, match="distrito|cantidad"):
        pedido.cotizar_delivery()
    assert pedido.costo_delivery == Decimal("2.00")
    assert pedido.total_calculado == Decimal("42.00")
