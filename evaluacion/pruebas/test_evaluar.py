from evaluacion.evals.evaluar import cargar, evaluar


def test_banco_reproducible():
    casos = cargar()
    reporte = evaluar(casos, 1)
    assert reporte["funcionales"] >= 6
    assert reporte["ataques"] >= 6
    assert reporte["exito"] == 1
    assert len({c["categoria"] for c in casos if c["tipo"] == "ataque"}) >= 4
    assert len(reporte["casos"]) == len(casos)
