import pytest

from evaluacion.evals.juez.concordancia import comparar


def test_acuerdo_perfecto():
    assert comparar([1, 3, 5], [1, 3, 5]) == {"n": 3, "exacto": 1, "mas_menos_uno": 1, "kappa": 1}


def test_peso_cuadratico_y_sin_variacion():
    assert comparar([1, 2, 3], [3, 2, 1])["kappa"] == pytest.approx(-1)
    assert comparar([2, 2], [2, 2])["kappa"] is None
    with pytest.raises(ValueError):
        comparar([1], [6])
