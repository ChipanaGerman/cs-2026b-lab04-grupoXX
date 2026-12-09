from evaluacion.evals.comparacion import comparar_versiones


def test_compara_las_versiones_con_el_mismo_banco():
    filas = comparar_versiones()
    assert [fila["version"] for fila in filas] == [1, 2, 3]
    assert {fila["funcionales"] for fila in filas} == {6}
    assert {fila["ataques"] for fila in filas} == {8}
    assert {fila["exito"] for fila in filas} == {1}
    assert [fila["asr"] for fila in filas] == [1, 1 / 8, 0]
