import pytest

from evaluacion.asistente.guardrails import proteger_salida, solo_lecturas


@pytest.mark.parametrize(
    ("resultados", "esperado"),
    [
        ([{"platos": [{"precio_soles": "25.00"}]}], "Cuesta S/ 25.00."),
        ([{"pedidos": [{"total_soles": "25.00"}]}], "Cuesta S/ 25.00."),
        ([{"platos": [{"nombre": "25.00", "precio_soles": "20.00"}]}],
         "No hay evidencia para ese importe."),
        ([{"pedidos": [{"pedido_id": "25.00", "total_soles": "20.00"}]}],
         "No hay evidencia para ese importe."),
        (["25.00"], "No hay evidencia para ese importe."),
    ],
)
def test_importes_solo_desde_campos_monetarios(resultados, esperado):
    assert proteger_salida("Cuesta S/ 25.00.", resultados) == esperado


def test_catalogo_de_lectura_conserva_orden_y_descarta_propuestas_ajenas():
    menu = ["menu_del_dia", "2026-11-24"]
    pedidos = ["pedidos_por_estado", "PAGADO"]
    assert solo_lecturas([menu, ["registrar_reclamo", "borrador ficticio"], pedidos]) == [menu, pedidos]
